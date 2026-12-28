# Legacy entry point. The public Skill bundles the canonical script only.
from pathlib import Path
import runpy
import sys

_target = (Path(__file__).resolve().parent / "../../ecommerce-tiktok-product/scripts/tiktok_product_rank_most_promoted.py").resolve()
sys.path.insert(0, str(_target.parent))
globals().update(runpy.run_path(str(_target), run_name=__name__))
