# Legacy entry point. The public Skill bundles the canonical script only.
from pathlib import Path
import runpy
import sys

_target = (Path(__file__).resolve().parent / "../../ecommerce-utility-patent-image-search/scripts/utility_patent_image_search.py").resolve()
sys.path.insert(0, str(_target.parent))
globals().update(runpy.run_path(str(_target), run_name=__name__))
