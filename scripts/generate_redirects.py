#!/usr/bin/env python3
"""Generate HTML redirect files for legacy URLs after quarto render."""

import argparse
import os
import shutil

REDIRECTS = {
    "links": "/resources/",
    "about": "/",
    # The all-posts archive used to be a separate page. Old links carry a
    # #category=... filter, which the redirect keeps (see TEMPLATE).
    "blog/all": "/blog/",
}

# Files to copy within the output dir (dest: source).
# Used for legacy feed URLs: feed readers don't follow meta-refresh redirects.
# Copied, not moved, because the /blog/ page advertises its feed at the
# original path (<link rel="alternate">), so it must keep existing too.
FILE_COPIES = {
    "rss.xml": "blog/index.xml",
}

TEMPLATE = """\
<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <script>location.replace("{target}" + location.hash);</script>
  <meta http-equiv="refresh" content="0; url={target}">
  <link rel="canonical" href="{target}">
  <title>Redirecting...</title>
</head>
<body>
  <p>Redirecting to <a href="{target}">{target}</a>...</p>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description="Generate redirect HTML files")
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("QUARTO_PROJECT_OUTPUT_DIR", "src/_site"),
        help="Quarto output directory (default: $QUARTO_PROJECT_OUTPUT_DIR or src/_site)",
    )
    args = parser.parse_args()

    for slug, target in REDIRECTS.items():
        out_dir = os.path.join(args.output_dir, slug)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "index.html")
        with open(out_path, "w") as f:
            f.write(TEMPLATE.format(target=target))
        print(f"Created redirect: /{slug}/ -> {target}")

    for dest, src in FILE_COPIES.items():
        src_path = os.path.join(args.output_dir, src)
        dest_path = os.path.join(args.output_dir, dest)
        if not os.path.exists(src_path):
            print(f"Warning: /{src} not found, skipping copy to /{dest}")
            continue
        shutil.copyfile(src_path, dest_path)
        print(f"Copied: /{src} -> /{dest}")


if __name__ == "__main__":
    main()
