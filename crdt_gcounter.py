#!/usr/bin/env python3
"""G-Counter and PN-Counter CRDTs."""
import sys

class GCounter:
    def __init__(self, node_id):
        self.id = node_id; self.counts = {}
    def increment(self, n=1): self.counts[self.id] = self.counts.get(self.id, 0) + n
    def value(self): return sum(self.counts.values())
    def merge(self, other):
        for k, v in other.counts.items(): self.counts[k] = max(self.counts.get(k, 0), v)

class PNCounter:
    def __init__(self, node_id):
        self.p = GCounter(node_id); self.n = GCounter(node_id)
    def increment(self, n=1): self.p.increment(n)
    def decrement(self, n=1): self.n.increment(n)
    def value(self): return self.p.value() - self.n.value()
    def merge(self, other): self.p.merge(other.p); self.n.merge(other.n)

if __name__ == "__main__":
    a, b = PNCounter("A"), PNCounter("B")
    a.increment(5); b.increment(3); a.decrement(2); b.decrement(1)
    a.merge(b)
    print(f"A: +5-2, B: +3-1 → merged = {a.value()} (expected 5)")
