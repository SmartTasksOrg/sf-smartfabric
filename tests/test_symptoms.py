"""Does this match what you're seeing?  —  sf-smartfabric symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Reproduces the fleet-level symptoms teams report with many agents/nodes, using the
real fleet_pressure() API. Edit the NodeSample list to match your own fleet.
"""
import sf_smartfabric as f


def _avg(samples):
    return sum(s.pressure for s in samples) / len(samples)


def check_symptom_hub_pressure_hidden_by_flat_average():
    """SYMPTOM: 'every node looked fine on the dashboard, but the fleet melted down.'
    A flat per-node average under-weights the busy hub everyone depends on;
    centrality-weighted fleet pressure surfaces it."""
    samples = [f.NodeSample("hub", 0.86, 0.9),
               f.NodeSample("leaf-1", 0.40, 0.2),
               f.NodeSample("leaf-2", 0.40, 0.2)]
    fp = f.fleet_pressure(samples, escalation_threshold=0.85)
    # the naive average looks calmer than the topology-weighted truth
    assert fp.value > _avg(samples)
    assert "hub" in fp.hot_nodes
    return samples, fp


def check_symptom_no_fleet_wide_hot_list():
    """SYMPTOM: 'we had no single list of which agents/nodes were in the danger band.'
    hot_nodes is that list, computed across the whole fleet at once."""
    fp = f.fleet_pressure([f.NodeSample("a", 0.9, 0.5),
                           f.NodeSample("b", 0.3, 0.5),
                           f.NodeSample("c", 0.88, 0.5)], escalation_threshold=0.85)
    assert set(fp.hot_nodes) == {"a", "c"} and fp.peak_node in {"a", "c"}
    return fp


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartfabric — do these symptoms match yours?")
    print("=" * 72)
    samples, fp = check_symptom_hub_pressure_hidden_by_flat_average()
    print("\n[1] 'Every node looked fine, but the fleet melted down.'")
    print(f"    per-node pressures : {[ (s.node_id, s.pressure) for s in samples ]}")
    print(f"    FLAT AVERAGE (what a naive dashboard shows): {_avg(samples):.3f}  -> looks calm")
    print(f"    WITH smartfabric (centrality-weighted)     : {fp.value:.3f}  hot={fp.hot_nodes}  -> the hub is flagged")
    fp2 = check_symptom_no_fleet_wide_hot_list()
    print("\n[2] 'We had no single list of which nodes were in the danger band.'")
    print(f"    WITH smartfabric: hot_nodes={fp2.hot_nodes}  peak={fp2.peak_node}@{fp2.peak_pressure}  -> escalate everywhere, now")
    print("\nReplace the NodeSample list with your own node pressures/centralities and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")

# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_hub_pressure_hidden_by_flat_average():
    check_symptom_hub_pressure_hidden_by_flat_average()
def test_symptom_no_fleet_wide_hot_list():
    check_symptom_no_fleet_wide_hot_list()
