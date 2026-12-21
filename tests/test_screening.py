import copy
import importlib.util
from pathlib import Path
import unittest

spec = importlib.util.spec_from_file_location('screening', Path(__file__).resolve().parents[1] / 'scripts/check_screening.py')
screening = importlib.util.module_from_spec(spec)
spec.loader.exec_module(screening)


class ScreeningTests(unittest.TestCase):
    def setUp(self):
        self.record = dict(id='2609.22987', title='Example experience memory',
                           abstract='We study persistent memory formed from execution experiences.',
                           memory_focus_quote='persistent memory formed from execution experiences',
                           memory_focus_reason='Studies how agents form and reuse persistent experience memory',
                           decision='include', direct=True, policy_version=screening.POLICY_VERSION,
                           track='procedural_memory', target='LLM agent',
                           memory_content='Verified execution experiences',
                           memory_operation='Retrieve and revise persistent records',
                           centrality='Tests cross-task reuse of those records',
                           evidence='Reported reuse ablation; limited task domain',
                           reason='Memory lifecycle is the central contribution',
                           source_url='https://arxiv.org/abs/2609.22987',
                           source_sha256='a' * 64, reading_scope='abstract_and_selected_sections',
                           sections_read='Sections 3, 4, 5: method, ablation and limitations',
                           body_source_url='https://arxiv.org/html/2609.22987v1',
                           body_source_sha256='b' * 64,
                           admission_evidence=dict(
                               kind='empirical',
                               primary_memory_contribution='Validation-aware revision of reusable execution records',
                               closest_prior_work='A fixed episodic retrieval baseline',
                               difference_from_prior_work='Revises invalidated procedures instead of replaying them',
                               body_evidence_quote='Removing record revision reduces held-out task success.',
                               body_evidence_locator='Section 4.2, Table 3',
                               limitations='Only the tested tool environments; synthetic fixture, not a real claim',
                               memory_specific_comparison='Disable revision with the same backbone, tools and retrieval budget',
                               strong_baseline='Matched-budget fixed episodic retrieval',
                               evaluation_setting='Held-out task families, repeated seeds',
                               quantitative_result='Synthetic fixture: 60 versus 45 percent success',
                               evidence_adequacy_reason='Separate tasks and repeat trials test the bounded reuse claim',
                               comparison_fairness='Same model, data and budget; remaining tool variability noted',
                               robustness_evidence='Table 4: held-out environments and repeated-seed uncertainty',
                               tradeoffs='Revision adds write latency; benefits limited to recurring tasks'),
                           curation_evidence=dict(
                               selection_value='Separates stale procedure correction from retrieval gains',
                               closest_reference_url='https://arxiv.org/abs/2609.10000',
                               incremental_value='Tests invalidation and repair absent in the fixed replay reference',
                               decisive_evidence_locator='Section 4.2, Tables 3 and 4',
                               verification_status='verified'),
                           experience_lifecycle='Executions form stored procedures, validated and reused across tasks')
        self.selected = [{'id': self.record['id']}]

    def check(self, record=None, history=()):
        return screening.validate(self.selected, [record or self.record], history)

    def test_direct_evidence_accepted(self):
        self.assertEqual(self.check(), [])

    def test_title_or_abstract_memory_signal(self):
        for title, abstract, quote in (
                ('MEMORY-based agents', 'We evaluate cross-task reuse.', 'MEMORY-based agents'),
                ('Agent evaluation', 'We study episodic memories.', 'episodic memories')):
            with self.subTest(quote=quote):
                self.assertEqual(self.check(self.record | dict(
                    title=title, abstract=abstract, memory_focus_quote=quote)), [])

    def test_adjacent_terms_and_body_only_evidence_rejected(self):
        for text in ('Skills and experience reuse', 'Memorization and forgetting',
                     'Continual learning with retrieval', 'MemoryBank and memoryless agents'):
            with self.subTest(text=text):
                r = self.record | dict(title=text, abstract=text,
                    reading_scope='abstract_and_selected_sections',
                    sections_read='Section 3: memory experiments',
                    evidence='Full body describes memory')
                self.assertTrue(any('no memory/memories' in e for e in self.check(r)))

    def test_topic_quote_must_be_from_a_single_official_field(self):
        for quote in ('We study memory lifecycle', 'persistent', 'memory formed from execution experiences Example'):
            self.assertTrue(self.check(self.record | {'memory_focus_quote': quote}))
        self.assertEqual(self.check(self.record | {
            'memory_focus_quote': 'persistent  memory\nformed from execution experiences'}), [])

    def test_missing_abstract_or_topic_evidence_and_old_policy_rejected(self):
        for field in ('abstract', 'memory_focus_quote', 'memory_focus_reason'):
            for value in ('', None, []):
                self.assertTrue(self.check(self.record | {field: value}), field)
        self.assertTrue(self.check(self.record | {'policy_version': '2026-09-30'}))

    def test_excluded_held_or_adjacent_never_approved(self):
        for change in ({'decision': 'exclude'}, {'decision': 'hold'}, {'direct': False}):
            self.assertTrue(self.check(self.record | change))

    def test_missing_mechanism_and_experience_rejected(self):
        for field in ('target', 'memory_content', 'memory_operation', 'centrality', 'evidence', 'experience_lifecycle'):
            r = copy.deepcopy(self.record)
            del r[field]
            self.assertTrue(self.check(r), field)

    def test_version_alias_deduplication(self):
        self.assertEqual(screening.normalize_id('https://arxiv.org/pdf/2609.22987v2.pdf'), '2609.22987')
        self.selected.append({'id': 'arXiv:2609.22987v2'})
        self.assertTrue(self.check())

    def test_reintroduction_requires_new_evidence(self):
        old = self.record | {'decision': 'exclude'}
        self.assertTrue(self.check(history=[old]))
        r = self.record | {'reassessment': dict(previous_source_sha256='a' * 64,
             new_source_url='https://arxiv.org/html/2609.22987v2',
             new_source_sha256='a' * 64, reason='New section addresses the prior objection')}
        self.assertTrue(self.check(r, [old]))
        r['reassessment']['new_source_sha256'] = 'b' * 64
        self.assertEqual(self.check(r, [old]), [])

    def test_reading_scope_and_official_source(self):
        self.assertTrue(self.check(self.record | {'sections_read': ''}))
        self.assertTrue(self.check(self.record | {'source_url': 'https://example.org/paper'}))

    def test_abstract_only_or_unlocated_body_cannot_admit(self):
        for scope in ('abstract', 'title_topic_screen', '', None):
            self.assertTrue(self.check(self.record | {'reading_scope': scope}))
        self.assertEqual(self.check(self.record | {'reading_scope': 'full_text'}), [])
        self.assertTrue(self.check(self.record | {'reading_scope': 'full_text', 'sections_read': ''}))

    def test_body_source_must_be_official_same_paper_and_hashed(self):
        for url in ('https://arxiv.org/html/2609.99999v1',
                    'https://example.org/2609.22987.pdf',
                    'https://arxiv.org/abs/2609.22987',
                    'https://arxiv.org/pdf/2609.22987?redirect=example.org',
                    'https://arxiv.org/html/2609.22987.pdf', None):
            self.assertTrue(self.check(self.record | {'body_source_url': url}), url)
        for url in ('https://arxiv.org/pdf/2609.22987',
                    'https://arxiv.org/pdf/2609.22987v2.pdf',
                    'https://arxiv.org/html/2609.22987v1'):
            self.assertEqual(self.check(self.record | {'body_source_url': url}), [])
        for value in ('', 'x' * 64, None):
            self.assertTrue(self.check(self.record | {'body_source_sha256': value}))

    def test_novelty_body_quote_and_limitations_required(self):
        for field in screening.ADMISSION_COMMON:
            for value in ('', None, []):
                a = self.record['admission_evidence'] | {field: value}
                self.assertTrue(self.check(self.record | {'admission_evidence': a}), field)
        for value in (None, [], '', {}, {'kind': []}, {'kind': 'conceptual'}):
            self.assertTrue(self.check(self.record | {'admission_evidence': value}))

    def test_system_score_alone_cannot_substitute_memory_evidence(self):
        for field in screening.ADMISSION_FIELDS['empirical']:
            a = self.record['admission_evidence'].copy()
            del a[field]
            self.assertTrue(self.check(self.record | {'admission_evidence': a}), field)

    def test_theory_requires_claim_assumptions_proof_and_lm_mapping(self):
        a = {k: v for k, v in self.record['admission_evidence'].items()
             if k in screening.ADMISSION_COMMON}
        a.update(kind='theoretical', formal_claim='A bound on LM state recall capacity',
                 assumptions='Finite-state storage under explicit noise assumptions',
                 proof_locator='Theorem 1 and Appendix A',
                 lm_memory_mapping='Maps the storage bound to recurrent language-model state')
        r = self.record | dict(track='llm_memory', admission_evidence=a)
        self.assertEqual(self.check(r), [])
        for field in screening.ADMISSION_FIELDS['theoretical']:
            self.assertTrue(self.check(r | {'admission_evidence': a | {field: ''}}))

    def test_surveys_require_systematic_methods_and_cannot_relabel(self):
        a = {k: v for k, v in self.record['admission_evidence'].items()
             if k in screening.ADMISSION_COMMON}
        a.update(kind='systematic_review', search_protocol='Specified sources, dates, queries and inclusion rules',
                 coverage='Counts and excluded categories in the search flow',
                 synthesis='Comparison of retention evidence and failure mechanisms')
        r = self.record | dict(track='memory_survey', admission_evidence=a)
        self.assertEqual(self.check(r), [])
        for field in screening.ADMISSION_FIELDS['systematic_review']:
            self.assertTrue(self.check(r | {'admission_evidence': a | {field: ''}}))
        self.assertTrue(self.check(self.record | {'track': 'memory_survey'}))
        self.assertTrue(self.check(self.record | {'admission_evidence': a}))

    def test_previous_policy_is_not_silently_upgraded(self):
        self.assertTrue(self.check(self.record | {'policy_version': '2026-10-09'}))

    def test_unverified_curation_cannot_publish(self):
        for value in (None, [], {}, {'verification_status': 'verified'}):
            self.assertTrue(self.check(self.record | {'curation_evidence': value}))
        for status in ('pending', 'hold', 'not_applicable', True, ''):
            c = self.record['curation_evidence'] | {'verification_status': status}
            self.assertTrue(self.check(self.record | {'curation_evidence': c}))
        for field in screening.CURATION_FIELDS:
            c = self.record['curation_evidence'] | {field: ''}
            self.assertTrue(self.check(self.record | {'curation_evidence': c}))
        for url in ('existing methods', 'https://', 'https://example.org', 'https://example.org/a b'):
            c = self.record['curation_evidence'] | {'closest_reference_url': url}
            self.assertTrue(self.check(self.record | {'curation_evidence': c}))

    def test_old_pending_includes_require_new_review(self):
        self.assertTrue(self.check(self.record | {'policy_version': '2026-12-07'}))

    def test_missing_or_duplicate_review(self):
        self.assertTrue(screening.validate(self.selected, [], []))
        self.assertTrue(screening.validate(self.selected, [self.record, self.record], []))

    def test_comment_links_not_additions(self):
        self.assertEqual(screening.paper_ids('<!-- https://arxiv.org/abs/2609.10000 --> https://arxiv.org/pdf/2609.22987v2'), {'2609.22987'})


if __name__ == '__main__':
    unittest.main()
