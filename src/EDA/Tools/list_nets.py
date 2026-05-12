"""List all components and net connections in a KiCad schematic file.

Uses the kicad-skip library to parse the schematic and trace wire
connectivity via a union-find structure.  Nets connected by same-named
labels, global labels, or shared power symbols are merged correctly.

Output format
-------------
COMPONENTS
  <Reference>:<Value>   e.g.  U1:74LS163

CONNECTIONS
  <Ref>.<PinName>(<PinNum>) -> <Ref>.<PinName>(<PinNum>)
  e.g.  U1.RCO(15) -> U2.ENT(10)
"""

import argparse
import sys
from collections import defaultdict

import skip


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _coord_key(x, y):
    """Round coordinates to avoid floating-point mismatches."""
    return (round(float(x), 3), round(float(y), 3))


def _get_reference(symbol):
    try:
        return symbol.property.Reference.value
    except AttributeError:
        return None


def _get_value(symbol):
    try:
        return symbol.property.Value.value
    except AttributeError:
        return "?"


# ---------------------------------------------------------------------------
# Union-find (path-compressed)
# ---------------------------------------------------------------------------

class UnionFind:
    def __init__(self):
        self._parent = {}

    def find(self, x):
        if x not in self._parent:
            self._parent[x] = x
        if self._parent[x] != x:
            self._parent[x] = self.find(self._parent[x])
        return self._parent[x]

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px != py:
            self._parent[px] = py


# ---------------------------------------------------------------------------
# Net builder
# ---------------------------------------------------------------------------

def build_nets(schem):
    """
    Trace wire connectivity and return a dict:
        net_root -> list of (reference, pin_name, pin_number)

    Nets are merged when connected by:
      * wires / junctions
      * same-named net labels
      * same-named global labels
      * power symbols with the same value
    """
    uf = UnionFind()
    coord_to_pins = defaultdict(list)   # coord -> [(ref, name, number), ...]

    # ---- 1. Collect component pin coordinates ----------------------------
    for sym in schem.symbol:
        ref = _get_reference(sym)
        if ref is None or ref.startswith("#"):
            continue
        try:
            for pin in sym.pin:
                loc = pin.location
                key = _coord_key(loc.x, loc.y)
                uf.find(key)                            # register node
                coord_to_pins[key].append((ref, pin.name, pin.number))
        except Exception:
            continue

    # ---- 2. Wire segments: union their two endpoints ---------------------
    try:
        for wire in schem.wire:
            sv = wire.start.value
            ev = wire.end.value
            sk = _coord_key(sv[0], sv[1])
            ek = _coord_key(ev[0], ev[1])
            uf.union(sk, ek)
    except Exception:
        pass

    # ---- 3. Net labels: same label value -> merge coords ----------------
    label_coords = defaultdict(list)
    try:
        for label in schem.label:
            loc = label.at
            # 'at' value is [x, y] or [x, y, angle]
            xy = loc.value
            key = _coord_key(xy[0], xy[1])
            uf.find(key)                                # register node
            label_coords[label.value].append(key)
    except Exception:
        pass

    for coords in label_coords.values():
        for i in range(1, len(coords)):
            uf.union(coords[0], coords[i])

    # ---- 4. Global labels: same value -> merge coords -------------------
    glabel_coords = defaultdict(list)
    try:
        for glabel in schem.global_label:
            loc = glabel.at
            xy = loc.value
            key = _coord_key(xy[0], xy[1])
            uf.find(key)
            glabel_coords[glabel.value].append(key)
    except Exception:
        pass

    for coords in glabel_coords.values():
        for i in range(1, len(coords)):
            uf.union(coords[0], coords[i])

    # ---- 5. Power symbols: same value -> merge pin coords ---------------
    power_coords = defaultdict(list)
    for sym in schem.symbol:
        ref = _get_reference(sym)
        if ref is None or not ref.startswith("#PWR"):
            continue
        try:
            val = _get_value(sym)
            for pin in sym.pin:
                loc = pin.location
                key = _coord_key(loc.x, loc.y)
                uf.find(key)
                power_coords[val].append(key)
        except Exception:
            continue

    for coords in power_coords.values():
        for i in range(1, len(coords)):
            uf.union(coords[0], coords[i])

    # ---- 6. Group pins by net root --------------------------------------
    nets = defaultdict(list)
    for coord, pins in coord_to_pins.items():
        root = uf.find(coord)
        for pin_info in pins:
            nets[root].append(pin_info)

    return nets


# ---------------------------------------------------------------------------
# Formatting helpers
# ---------------------------------------------------------------------------

def _pin_str(ref, name, number):
    return f"{ref}.{name}({number})"


def _sort_key_ref(ref):
    """Sort references like U1, U2, U10, R1 … naturally."""
    import re
    m = re.match(r"([A-Za-z_#]+)(\d+)(.*)", ref)
    if m:
        return (m.group(1), int(m.group(2)), m.group(3))
    return (ref, 0, "")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="List components and net connections in a KiCad schematic."
    )
    parser.add_argument(
        "schematic",
        help="Path to the KiCad schematic file (.kicad_sch)",
    )
    args = parser.parse_args()

    try:
        schem = skip.Schematic(args.schematic)
    except FileNotFoundError:
        print(f"Error: file not found: {args.schematic}", file=sys.stderr)
        sys.exit(1)
    except Exception as exc:
        print(f"Error loading schematic: {exc}", file=sys.stderr)
        sys.exit(1)

    # ---- Section 1: Components ------------------------------------------
    print("=" * 60)
    print("COMPONENTS")
    print("=" * 60)

    components = []
    for sym in schem.symbol:
        ref = _get_reference(sym)
        if ref is None or ref.startswith("#"):
            continue
        val = _get_value(sym)
        components.append((ref, val))

    components.sort(key=lambda rv: _sort_key_ref(rv[0]))
    for ref, val in components:
        print(f"  {ref}:{val}")

    # ---- Section 2: Connections -----------------------------------------
    print()
    print("=" * 60)
    print("CONNECTIONS")
    print("=" * 60)

    nets = build_nets(schem)

    connections = set()
    for pins in nets.values():
        if len(pins) < 2:
            continue
        for i, pin_i in enumerate(pins):
            for j in range(i + 1, len(pins)):
                a = _pin_str(*pin_i)
                b = _pin_str(*pins[j])
                if a > b:
                    a, b = b, a
                connections.add((a, b))

    for a, b in sorted(connections):
        print(f"  {a} -> {b}")

    if not connections:
        print("  (no connections found)")


if __name__ == "__main__":
    main()
