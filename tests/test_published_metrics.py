"""공개된 PageRank와 차수를 공개 엣지에서 다시 계산해 대조한다."""

import unittest
from pathlib import Path

import networkx as nx
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data"


class PublishedMetricsTest(unittest.TestCase):
    def test_node_metrics_match_runtime_edges(self):
        edges = pd.read_csv(DATA / "final_data_03_dependency_edges.csv")
        results = pd.read_csv(DATA / "final_data_05_model_analysis_results.csv")
        runtime = edges[edges["is_runtime_dependency"]]
        nodes = results[results["record_type"] == "node_metric"]
        self.assertEqual(nodes["snapshot_label"].nunique(), 5)
        for label, published in nodes.groupby("snapshot_label"):
            with self.subTest(label):
                part = runtime[runtime["snapshot_label"] == label]
                graph = nx.from_pandas_edgelist(part, "source", "target", create_using=nx.DiGraph)
                published = published.set_index("package")
                self.assertEqual(set(published.index), set(graph))
                recomputed = pd.DataFrame({
                    "pagerank": nx.pagerank(graph),  # 가중치 없음
                    "in_degree": dict(graph.in_degree()),
                    "out_degree": dict(graph.out_degree()),
                }).loc[published.index]
                difference = (published[recomputed.columns] - recomputed).abs().to_numpy().max()
                self.assertLess(difference, 1e-6)


if __name__ == "__main__":
    unittest.main()
