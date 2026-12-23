"""Draws the whole journey into train/. Needs: pip install fonttools brotli
Run: python3 tools/build.py [name ...]"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import scenes1
import scenes2
S = scenes1.SCENES + scenes2.SCENES
OUT = pathlib.Path(__file__).resolve().parent.parent / "train"


def draw(i):
    name, fn = S[i]
    svg = fn().out()
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    return name, len(svg.encode()) / 1024


if __name__ == "__main__":
    from multiprocessing import Pool
    OUT.mkdir(exist_ok=True)
    todo = [i for i, (n, _) in enumerate(S) if len(sys.argv) == 1 or any(a in n for a in sys.argv[1:])]
    with Pool(3) as pool:
        done = pool.map(draw, todo, chunksize=1)
    print("\n".join(f"{n:22s}{k:7.1f} KB" for n, k in done), f"\ntotal {sum(k for _, k in done):.0f} KB")
