"""
deploy.py — Build Astro site and deploy to Cloudflare Pages.

Steps:
1. Run Astro build (outputs to ../dist/)
2. Deploy via wrangler pages deploy
3. Verify deployment succeeded

Phase 3: Implements actual Cloudflare Pages deployment.
"""

import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).parent.parent
ASTRO_DIR = PROJECT_ROOT / "astro"
DIST_DIR = PROJECT_ROOT / "dist"


def build_site() -> bool:
    """Run Astro build."""
    result = subprocess.run(
        ["npm", "run", "build"],
        cwd=str(ASTRO_DIR),
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"Astro build failed:\n{result.stderr}")
        return False
    print("Astro build succeeded")
    return True


def deploy_to_cloudflare() -> bool:
    """Deploy dist/ to Cloudflare Pages."""
    # Phase 3: implement with wrangler
    # subprocess.run([
    #     "npx", "wrangler", "pages", "deploy", str(DIST_DIR),
    #     "--project-name=first-light",
    # ], check=True)
    print("[stub] Would deploy to Cloudflare Pages")
    return True


def main():
    print("Building site...")
    if not build_site():
        sys.exit(1)

    print("Deploying...")
    if not deploy_to_cloudflare():
        sys.exit(1)

    print("Deploy complete")


if __name__ == "__main__":
    main()
