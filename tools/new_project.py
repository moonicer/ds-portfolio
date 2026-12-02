"""Create a new portfolio project in the same style as the others.

Run from the repo root:
    python tools/new_project.py "Can we predict X from Y?"
    python tools/new_project.py "Can we predict X from Y?" --slug x-from-y

It creates:
    NN-slug/                       project folder with README.md, images/ and data/
    site/content/projects/NN-slug.toml   the project's page on the website (fill in the TODOs)
and adds a row to the project table in the main README.md.
Then: put your notebook in the folder, fill in the TODOs, run  python site/build.py .  and push.
"""
import argparse, datetime, glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "site", "content", "projects")


def slugify(text):
    words = re.sub(r"[^a-z0-9\s-]", "", text.lower()).split()
    stop = {"a", "an", "the", "of", "to", "in", "on", "for", "and", "can", "we", "does", "do", "is", "what", "which", "how"}
    keep = [w for w in words if w not in stop][:5] or words[:5]
    return "-".join(keep)


def next_number(pattern):
    nums = [int(m.group(1)) for p in glob.glob(pattern) if (m := re.match(r"(\d\d)-", os.path.basename(p)))]
    return max(nums, default=0) + 1


README = """# {title}

**Notebook:** [{notebook}]({notebook})

## Question
TODO: What did you want to find out?

## Data
- **Source:** TODO (name and link)
- **One row:** TODO
- **Size:** TODO rows and variables

## Method
TODO: Which models you used and why.

## Main result
TODO: The answer in 2–3 sentences.

![Key plot](images/key_plot.png)

## What I learned
TODO: One or two sentences.
"""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("title", help="the question your project answers, used as its title")
    ap.add_argument("--slug", help="short name for folder and web address (default: made from the title)")
    a = ap.parse_args()

    slug = a.slug or slugify(a.title)
    folder = f"{next_number(os.path.join(ROOT, '[0-9][0-9]-*')):02d}-{slug}"
    toml_name = f"{next_number(os.path.join(CONTENT, '[0-9][0-9]-*.toml')):02d}-{slug}.toml"
    notebook = f"{slug.replace('-', '_')}.ipynb"

    if os.path.exists(os.path.join(ROOT, folder)) or glob.glob(os.path.join(CONTENT, f"*-{slug}.toml")):
        sys.exit(f"A project called '{slug}' already exists. Choose another --slug.")

    # 1. project folder
    os.makedirs(os.path.join(ROOT, folder, "images"))
    os.makedirs(os.path.join(ROOT, folder, "data"))
    with open(os.path.join(ROOT, folder, "README.md"), "w", encoding="utf-8") as f:
        f.write(README.format(title=a.title, notebook=notebook))

    # 2. website page content, from the template
    with open(os.path.join(CONTENT, "_TEMPLATE.toml"), encoding="utf-8") as f:
        text = f.read()
    text = text.split("\n\n", 1)[1]  # drop the template's instructions header
    for key, value in {"__SLUG__": slug, "__TITLE__": a.title.replace('"', "'"), "__FOLDER__": folder,
                       "__NOTEBOOK__": notebook, "__YEAR__": str(datetime.date.today().year)}.items():
        text = text.replace(key, value)
    with open(os.path.join(CONTENT, toml_name), "w", encoding="utf-8") as f:
        f.write(f"# Website page for: {a.title}\n# Fill in every TODO, then run:  python site/build.py .\n\n" + text)

    # 3. row in the main README's project table
    readme = os.path.join(ROOT, "README.md")
    with open(readme, encoding="utf-8") as f:
        lines = f.read().split("\n")
    rows = [i for i, l in enumerate(lines) if re.match(r"\|\s*(\d+|★)\s*\|", l)]
    if rows:
        n = next_number(os.path.join(ROOT, "[0-9][0-9]-*")) - 1
        lines.insert(rows[-1] + 1, f"| {n} | [{a.title}]({folder}/) | TODO: one line | TODO: tools |")
        with open(readme, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    print(f"""Created:
  {folder}/                          put {notebook} here; save the key plot to images/key_plot.png
  site/content/projects/{toml_name}   fill in the TODOs (they show as red boxes on the site)
  README.md                          new row in the project table

Next:
  1. Write the notebook, fill in the TODOs
  2. python site/build.py .      (rebuilds the website pages)
  3. git add .  &&  git commit -m "Add {slug} project"  &&  git push""")


if __name__ == "__main__":
    main()
