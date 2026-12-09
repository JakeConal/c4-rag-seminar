import importlib.util
import unittest
from pathlib import Path
from unittest.mock import patch


HAS_DOCS = all(importlib.util.find_spec(name) for name in ('reportlab', 'markdown_it'))


@unittest.skipUnless(HAS_DOCS, 'Install requirements-docs.txt to test PDF rendering')
class SlideSelectionTest(unittest.TestCase):
    def render(self, expanded=False):
        from scripts import render_seminar

        summary = {'fixture_only': False, 'run_count': 5, 'across_runs': {}}
        environment = {'pilot': False}
        chunking = {}
        results = Path('results/example')
        files = {
            results / 'summary.json': summary,
            results / 'environment.json': environment,
            results / 'chunk-ablation/summary.json': chunking,
        }
        argv = ['render_seminar', '--slides-only', '--results', str(results)]
        if expanded:
            argv.append('--expanded-slides')
        with patch('sys.argv', argv), \
                patch.object(render_seminar, 'read_json', side_effect=files.__getitem__), \
                patch.object(render_seminar, 'diagnostics'), \
                patch.object(render_seminar, 'export_display_values'), \
                patch.object(render_seminar, 'render_report') as report, \
                patch.object(render_seminar, 'Slides') as slides:
            render_seminar.main()
            slides.assert_called_once_with(compact=not expanded)
            report.assert_not_called()
            return [call[0] for call in slides.return_value.method_calls]

    def test_default_is_the_original_nine_slides(self):
        self.assertEqual(self.render(), [
            'cover', 'pipeline', 'chunking', 'protocol', 'quality',
            'latency', 'evidence', 'ablation', 'decision', 'canvas.save',
        ])

    def test_expanded_slides_remain_explicitly_available(self):
        self.assertEqual(self.render(expanded=True), [
            'cover', 'workflow', 'pipeline', 'chunking', 'protocol',
            'metrics_example', 'quality', 'latency', 'evidence', 'ablation',
            'limits', 'decision', 'reproducibility', 'tuning', 'questions',
            'sources', 'canvas.save',
        ])


if __name__ == '__main__':
    unittest.main()
