from ai_rearch_migration_wave_planner_lab.core import Signal, gate
assert gate([Signal("a",90),Signal("b",80)])
assert not gate([Signal("a",15,3),Signal("b",99)])
print("PASS")
