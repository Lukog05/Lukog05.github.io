"""Builds the static site: index.html, one page per project, 404.html and privacy.html.

Run:  python build.py
Edit the PROJECTS list to add or change a project, then run the script and commit the output.
Copy rules (landing-page-design skill): sentence case, no hyphens in ordinary copy
(tool names such as scikit-learn keep theirs), no "I", "we" or "they".
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://lukog05.github.io"

PROJECTS = [
    {
        "slug": "or-delay-analysis",
        "title": "Operating room delay analysis",
        "tag": "Data analysis",
        "card": "Delay analysis of 133,158 operations for Rigshospitalet. A random forest flags long delays with AUC 0.87.",
        "meta": "DTU 42576 From Analytics to Action · Partner: Rigshospitalet · June 2026",
        "stats": [("133,158", "completed operations analysed"), ("~43 min", "median delay when room preparation is late"), ("0.87", "AUC for delays over 30 min")],
        "blocks": [
            ("Problem", "p", ["Operations at the hospital often start later than planned. The goal: find which factors cause the delays and which ones the hospital can act on."]),
            ("Approach", "ul", [
                "Data: 2 years of operations, 247 variables, 133,158 completed operations.",
                "Descriptive analysis of start delays across the operating day.",
                "Random forest classifier that flags operations delayed by more than 30 min.",
                "Clustering with k-means (k = 4) and PCA on 83,585 cases to find groups of similar operations.",
            ]),
            ("Results", "ul", [
                "Late room preparation is the main lever: median delay of 43 min when preparation is late, against −3 min when it is on time.",
                "65% of first operations of the day start late. 72.7% of all operations are delayed, and 33.1% are delayed by more than 30 min.",
                "Delay classifier: AUC 0.87, accuracy 0.80.",
            ]),
        ],
        "tools": ["Python", "pandas", "scikit-learn", "Random forest", "k-means", "PCA"],
        "code_note": "The hospital data is confidential. This page shows aggregate results only, and the code is not public.",
    },
    {
        "slug": "mushroom-mlops",
        "title": "Mushroom safety classification MLOps pipeline",
        "tag": "MLOps",
        "card": "Image classifier with 4 safety classes, versioned data, CI, Docker and FastAPI on Google Cloud Run. Load tested at 242 requests/s.",
        "meta": "DTU 02476 Machine Learning Operations · January 2025",
        "stats": [("4", "safety classes"), ("68%", "test coverage across 12 tests"), ("242 req/s", "load test on Cloud Run")],
        "blocks": [
            ("Problem", "p", ["Classify mushroom images into 4 safety classes: edible, conditionally edible, poisonous and deadly. The data is imbalanced: fewer than 50 images in the deadly class, more than 1,500 in the other classes. The course goal: a reproducible pipeline from data to a deployed model, not only a model."]),
            ("Pipeline", "ul", [
                "Data versioning with DVC. Image augmentation with Albumentations.",
                "Training with PyTorch Lightning, configuration with Hydra, experiment tracking with Weights & Biases.",
                "3 Docker images: training, API and frontend.",
                "CI with GitHub Actions: linting, tests and coverage on several operating systems and Python versions.",
                "Training on Vertex AI. FastAPI backend and Streamlit frontend on Cloud Run. Builds with Cloud Build, data in Cloud Storage.",
                "Documentation with MkDocs.",
            ]),
            ("Results", "ul", [
                "Deployed API and frontend on Google Cloud Run.",
                "Load test: 242 requests per second with 2 to 3% failed requests.",
            ]),
        ],
        "tools": ["Python", "PyTorch Lightning", "DVC", "Hydra", "Weights & Biases", "Docker", "GitHub Actions", "FastAPI", "Streamlit", "GCP"],
        "code": ("https://github.com/Radu-s-Org-DTU/dtu_mlops_project", "View the code on GitHub"),
    },
    {
        "slug": "multi-agent-pathfinding",
        "title": "Multi agent pathfinding client",
        "tag": "Planning and search",
        "card": "3rd place overall and 1st place for solving time in the DTU course competition. 51 of 69 levels solved.",
        "meta": "DTU 02285 Artificial Intelligence and Multi Agent Systems · June 2026",
        "stats": [("1st", "place for solving time"), ("3rd", "place overall"), ("51 / 69", "competition levels solved")],
        "blocks": [
            ("Problem", "p", ["Many agents move boxes to goal cells on a shared grid without collisions. Each level has a timeout of 3 minutes and a limit of 20,000 joint actions. The course ends with a competition across all clients."]),
            ("Approach", "ul", [
                "Goal assignment with the Hungarian algorithm.",
                "Fallback chain of planners: joint A*, PIBT, greedy search, CBS and cooperative A*.",
                "Plan repair with Large Neighbourhood Search (LNS2).",
            ]),
            ("Results", "ul", [
                "3rd place overall and 1st place for solving time in the course competition.",
                "51 of 69 levels solved, 48 of them in under 1 second.",
            ]),
        ],
        "tools": ["Python", "A*", "CBS", "PIBT", "LNS2", "Hungarian algorithm"],
        "code": ("https://github.com/Lukog05/Multiagent", "View the code on GitHub"),
    },
    {
        "slug": "diabetes-bayesian-models",
        "title": "Bayesian models for diabetes risk prediction",
        "tag": "Bayesian machine learning",
        "card": "Hierarchical Bayesian logistic regression, Gaussian processes and mixtures in Pyro. Best test AUC 0.838.",
        "meta": "DTU 42186 Model Based Machine Learning · May 2026",
        "stats": [("5", "models, each adding one Bayesian component"), ("0.838", "best test AUC, hierarchical Bayesian logistic regression"), ("0.070", "best calibration error, Gaussian process")],
        "blocks": [
            ("Problem", "p", ["Predict diabetes onset within five years, with calibrated probabilities, a ranking of the clinical features, and correct handling of missing values. A second question: does the data contain hidden patient subtypes?"]),
            ("Data", "ul", [
                "Pima Indians Diabetes Database (public): 768 patients, 8 clinical features, 34.9% positive cases.",
                "Zero values treated as missing: 48.7% of insulin values and 29.6% of skin thickness values.",
                "Stratified split: 537 training and 231 test patients.",
            ]),
            ("Models", "ul", [
                "M0: logistic regression baseline (scikit-learn).",
                "M1: hierarchical Bayesian logistic regression with one intercept per age group, fitted with stochastic variational inference and checked against NUTS (0 divergences).",
                "M2: Gaussian process classifier with an ARD kernel for feature relevance.",
                "M3: M2 plus Bayesian imputation of 652 missing values as latent variables.",
                "M4: mixture of two models, each a linear term plus a Gaussian process, with the discrete assignment summed out by enumeration.",
                "Model checks: prior and posterior predictive checks, WAIC, reliability diagrams and a stability check over 3 seeds.",
            ]),
            ("Results", "ul", [
                "Test AUC: 0.837 (M0), 0.838 (M1), 0.826 (M2), 0.825 (M3), 0.828 (M4). Extra model components did not raise AUC on this small dataset.",
                "Calibration: the Gaussian process model M2 has the lowest expected calibration error, 0.070 against 0.075 for the baseline.",
                "Model fit: the mixture M4 has the best WAIC (509.5 against 514.6 for M1).",
                "Feature relevance from the ARD length scales: glucose first, then age, insulin and BMI. Blood pressure is the least relevant.",
                "No distinct patient subtypes: the two mixture components have nearly identical length scales.",
                "Stable results: test AUC of M3 varies by 0.0003 across 3 random seeds.",
            ]),
        ],
        "tools": ["Python", "Pyro", "PyTorch", "scikit-learn", "Gaussian processes", "Variational inference", "MCMC (NUTS)"],
        "code_note": "The repository is private.",
    },
    {
        "slug": "stereo-perception-tracking",
        "title": "Stereo perception and 3D tracking pipeline",
        "tag": "Computer vision",
        "card": "Stereo calibration, depth, YOLO detection and 3D Kalman tracking of road users through occlusions.",
        "meta": "DTU 34759 Perception for Autonomous Systems · December 2025",
        "stats": [("3", "stereo driving sequences of 145, 209 and 286 frames"), ("8 steps", "from calibration to 3D tracks and demo video")],
        "blocks": [
            ("Problem", "p", ["Detect pedestrians, cyclists and cars in stereo camera images of street scenes, estimate the distance to each one, and follow each object in 3D, also when it is hidden for a few frames."]),
            ("Pipeline", "ol", [
                "Stereo calibration from 19 chessboard image pairs, with the boards of highest error removed before a second pass.",
                "Rectification of all sequences and a check of the vertical misalignment after rectification.",
                "Disparity with OpenCV SGBM block matching, converted to depth in the range 0.5 m to 80 m, plus 3D point clouds.",
                "2D detection of people, bicycles and vehicles with a pretrained YOLO model.",
                "3D position of each detection from the median depth around the box centre and the pinhole camera model.",
                "3D tracking with one constant velocity Kalman filter per object and Hungarian matching on 3D distance.",
                "Occlusion handling: a track survives up to 8 frames without a detection, with the Kalman filter predicting its position.",
                "Labelled output frames with track ID, class and distance, joined into a demo video.",
            ]),
        ],
        "figure": ("detections.png", "Street scene with bounding boxes around detected people, a bicycle and a truck", "2D detections on a frame of sequence 1, before depth and 3D tracking."),
        "tools": ["Python", "OpenCV", "Ultralytics YOLO", "PyTorch", "Kalman filter", "SciPy", "Open3D"],
        "code": ("https://github.com/pars-ema/Perception12/tree/main/Final_Project", "View the code on GitHub"),
    },
    {
        "slug": "anime-network-analysis",
        "title": "Anime production and character network analysis",
        "tag": "Network science",
        "card": "Role and character networks from 38,013 staff and 3,947 characters via the AniList API. Louvain, disparity filter and sentiment.",
        "meta": "DTU 02805 Social Graphs and Interactions · December 2025",
        "stats": [("38,013", "staff across 1,533 anime"), ("1,578", "production roles in the role network"), ("127,065", "edges between 3,947 characters")],
        "blocks": [
            ("Problem", "p", ["Do the communities and hubs of the story world match those of the production industry? Two networks built from AniList data answer this: one of production staff roles, one of characters."]),
            ("Data", "ul", [
                "Custom Python scraper for the public AniList GraphQL API, with resume support and a limit of 30 requests per minute.",
                "Production data: anime with more than 100 listed staff, which reduces 21,752 anime to 1,533, with 38,013 staff and 1,578 roles.",
                "Character data: 100 anime from the AniList top list, 3,947 characters.",
            ]),
            ("Approach", "ul", [
                "Role familiarity network: two roles are linked when the same staff member held both. 1,578 nodes and 7,869 edges.",
                "Backbone extraction with the disparity filter to keep only the significant role links.",
                "Directed role order graph (5,214 edges) that shows which role staff hold first, as a view of career paths.",
                "Character network: characters linked by shared anime. Louvain community detection, degree, clustering and density per genre.",
                "Sentiment of 3,045 character descriptions with TextBlob, compared across genres and between central and peripheral characters.",
            ]),
            ("Results", "ul", [
                "Character network: dense local clusters, with average clustering 0.98 and a diameter of 9 in the largest component.",
                "Hub roles in the production backbone: background art, animation director, episode director, production assistant and production desk.",
                "Background art links strongly to CG set and prop modelling, a sign of CG work entering painted backgrounds.",
                "Inbetweening links to key animation, and key animation links to animation direction: a visible career path in the industry.",
            ]),
        ],
        "figure": ("role-backbone.png", "Backbone of the role familiarity network after the disparity filter, with the 10 roles of highest degree highlighted", "Role familiarity network backbone after the disparity filter. Right: the roles with the highest degree."),
        "tools": ["Python", "NetworkX", "python-louvain", "TextBlob", "GraphQL API", "pandas", "matplotlib"],
        "code": ("https://github.com/Lukog05/Social_Graphs_and_Interactions/tree/main/Final%20Assignment", "View the code on GitHub"),
    },
    {
        "slug": "fake-face-detection",
        "title": "Fake face detection",
        "tag": "Deep learning",
        "card": "Comparison of 5 deep learning models for real versus AI generated faces. Best test accuracy 91.8%.",
        "meta": "DTU 02456 Deep Learning · December 2024",
        "stats": [("5", "models compared"), ("91.8%", "best test accuracy")],
        "blocks": [
            ("Problem", "p", ["Tell real face photos apart from AI generated ones, and test how a face emotion model behaves on generated faces."]),
            ("Approach", "ul", [
                "5 models compared on the same data of real and generated faces, including a classifier based on ResNet50.",
                "An emotion recognition model tested on real faces and on AI generated faces.",
            ]),
            ("Results", "ul", [
                "Best test accuracy: 91.8% (encoding model).",
                "The emotion model reaches 63.4% on real faces but only 26.8% on AI generated faces.",
            ]),
        ],
        "tools": ["Python", "PyTorch", "ResNet50"],
        "code": ("https://github.com/Lukog05/Deep-Learning-Project", "View the code on GitHub"),
    },
    {
        "slug": "hpc-wall-heating",
        "title": "Wall heating simulation (HPC)",
        "tag": "High performance computing",
        "card": "Parallel heat simulation over 4,571 building floorplans with multiprocessing, Numba and CUDA.",
        "meta": "DTU 02613 Python and High Performance Computing · June 2025",
        "stats": [("4,571", "building floorplans")],
        "blocks": [
            ("Problem", "p", ["Simulate how heat from the walls spreads through the rooms of 4,571 building floorplans. A plain Python loop is too slow for a dataset of this size."]),
            ("Approach", "ul", [
                "Parallel processing with Python multiprocessing, with static and dynamic scheduling compared.",
                "Simulation kernel compiled just in time with Numba.",
                "GPU versions of the simulation with CUDA.",
            ]),
        ],
        "tools": ["Python", "NumPy", "multiprocessing", "Numba", "CUDA"],
    },
]

SKILLS = [
    ("AI and LLM", ["Python", "PyTorch", "scikit-learn", "Claude API", "LLM agents", "MCP"]),
    ("MLOps and cloud", ["Docker", "GitHub Actions", "DVC", "Weights & Biases", "GCP"]),
    ("Data and BI", ["SQL", "pandas", "NumPy", "Power BI", "Excel", "SAP S/4HANA"]),
    ("Automation and web", ["n8n", "JavaScript", "REST APIs", "React", "PostgreSQL", "Git"]),
]

LINKEDIN = "https://www.linkedin.com/in/gokuldesu/"
GITHUB = "https://github.com/Lukog05"


def e(text):
    return escape(text, quote=True)


def head(title, desc, root, path):
    url = f"{SITE}/{path}"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://unpkg.com/@phosphor-icons/web@2.1.1/src/regular/style.css">
<link rel="stylesheet" href="{root}style.css">
<script>document.documentElement.classList.add('js');</script>
</head>
<body>
<div class="bg" aria-hidden="true"><div class="bg-glow"></div><div class="bg-dots"></div><div class="bg-hot"></div><div class="bg-grain"></div></div>
<a class="skip button-sm" href="#main">Skip to content</a>
"""


def nav(root, current):
    links = [
        ("Projects", f"{root}#projects", current == "projects"),
        ("About", f"{root}#about", False),
        ("LinkedIn", LINKEDIN, False),
        ("GitHub", GITHUB, False),
    ]

    def li(cls, i, label, href, cur):
        aria = ' aria-current="page"' if cur else ""
        return f'<li><a class="{cls}" style="--i:{i}" href="{href}"{aria}>{label}</a></li>'

    bar = "\n      ".join(li("title-4", i, *l) for i, l in enumerate(links))
    panel = "\n    ".join(li("heading-4", i, *l) for i, l in enumerate(links))
    return f"""<nav class="nav" aria-label="Main">
  <a class="brand caption-4" href="{root or './'}" aria-label="Gokul Desu, home">GD</a>
  <ul class="nav-links">
      {bar}
  </ul>
  <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="menu" aria-label="Open menu"><span></span><span></span></button>
</nav>
<div class="menu" id="menu">
  <ul>
    {panel}
  </ul>
</div>
"""


def footer(root):
    return f"""<footer>
  <div class="wrap caption-2">
    <span>Gokul Desu · Copenhagen, Denmark</span>
    <nav aria-label="Footer">
      <a class="text-link" href="{LINKEDIN}">LinkedIn</a>
      <a class="text-link" href="{GITHUB}">GitHub</a>
      <a class="text-link" href="{root}privacy.html">Privacy</a>
    </nav>
  </div>
</footer>
<script src="{root}site.js"></script>
</body>
</html>
"""


def index():
    cards = "\n".join(
        f"""      <a class="card reveal" style="--d:{i % 2}" href="projects/{p['slug']}/">
        <span class="tag caption-4">{e(p['tag'])}</span>
        <h3 class="title-1">{e(p['title'])}</h3>
        <p class="body-6">{e(p['card'])}</p>
        <span class="open button-sm">Open project <i class="ph ph-arrow-up-right" aria-hidden="true"></i></span>
      </a>"""
        for i, p in enumerate(PROJECTS)
    )
    skills = "\n".join(
        f"""        <div class="skill-group">
          <h3 class="title-3">{e(name)}</h3>
          <ul class="chips caption-1">{''.join(f'<li>{e(s)}</li>' for s in items)}</ul>
        </div>"""
        for name, items in SKILLS
    )
    desc = "Eight AI and data projects by Gokul Desu: machine learning pipelines, Bayesian models, planning agents and hospital data analysis."
    body = f"""<main id="main">
  <section class="hero">
    <div class="wrap">
      <h1 class="heading-1 reveal">AI and data projects<br>with measured results</h1>
      <p class="sub reveal" style="--d:1">Eight projects by Gokul Desu: machine learning pipelines, Bayesian models, planning agents and data analysis for a hospital.</p>
      <a class="btn button-md reveal" style="--d:2" href="#projects">See the projects <i class="ph ph-arrow-down" aria-hidden="true"></i></a>
      <p class="proof-line caption-2 reveal" style="--d:3">Two years at IBM · AI engineering at Enclaverse · MSc in Autonomous Systems at DTU, June 2027</p>
      <div class="tiles">
        <a class="tile reveal" style="--d:1" href="projects/or-delay-analysis/"><b class="heading-3">133,158</b><span class="body-6">hospital operations analysed to find what delays surgery</span></a>
        <a class="tile reveal" style="--d:2" href="projects/multi-agent-pathfinding/"><b class="heading-3">1st place</b><span class="body-6">for solving time in the DTU multi agent planning competition</span></a>
        <a class="tile reveal" style="--d:3" href="projects/mushroom-mlops/"><b class="heading-3">242 req/s</b><span class="body-6">load test of an image classifier deployed on Google Cloud Run</span></a>
      </div>
    </div>
  </section>

  <section id="projects">
    <div class="wrap">
      <div class="section-head reveal">
        <h2 class="heading-2">Projects</h2>
        <p class="body-3">Each page states the problem, the approach, the measured result and the tools.</p>
      </div>
      <div class="cards">
{cards}
      </div>
    </div>
  </section>

  <section class="tagline" aria-label="Summary">
    <div class="wrap">
      <p class="heading-3">Every project here ends in something measured: a ranked result, a deployed service, or a number a hospital can act on.</p>
    </div>
  </section>

  <section id="about">
    <div class="wrap about-grid">
      <div class="reveal">
        <h2 class="heading-2">About</h2>
        <p class="body-3" style="margin-top: var(--s-300)">Gokul Desu is completing an MSc in Autonomous Systems at the Technical University of Denmark, with graduation in June 2027.</p>
        <p class="body-3">Before DTU: two years as an Associate Consultant at IBM on SAP order to cash projects. Now: AI engineering and operations at Enclaverse, building LLM agents and automation workflows.</p>
      </div>
      <div class="reveal" style="--d:1">
{skills}
      </div>
    </div>
  </section>

  <section class="final">
    <div class="wrap reveal">
      <h2 class="heading-2">Pick a project and read the result</h2>
      <a class="btn button-md" href="#projects">See the projects <i class="ph ph-arrow-up" aria-hidden="true"></i></a>
    </div>
  </section>
</main>
"""
    return head("Gokul Desu · AI and data projects", desc, "", "") + nav("", "projects") + body + footer("")


def block(title, kind, items):
    if kind == "p":
        inner = "\n".join(f'    <p class="body-3">{e(t)}</p>' for t in items)
    else:
        lis = "\n".join(f"      <li>{e(t)}</li>" for t in items)
        inner = f'    <{kind} class="body-3">\n{lis}\n    </{kind}>'
    return f'  <div class="block reveal">\n    <h2 class="heading-5">{e(title)}</h2>\n{inner}\n  </div>'


def project(p):
    root = "../../"
    stats = "\n".join(f'    <div class="stat"><b class="heading-4">{e(v)}</b><span class="body-6">{e(l)}</span></div>' for v, l in p["stats"])
    parts = [block(*b) for b in p["blocks"]]
    if "figure" in p:
        src, alt, cap = p["figure"]
        parts.append(f'  <figure class="block reveal">\n    <img src="{src}" alt="{e(alt)}" loading="lazy">\n    <figcaption class="caption-2">{e(cap)}</figcaption>\n  </figure>')
    chips = "".join(f"<li>{e(t)}</li>" for t in p["tools"])
    parts.append(f'  <div class="block reveal">\n    <h2 class="heading-5">Tools</h2>\n    <ul class="chips caption-1">{chips}</ul>\n  </div>')
    if "code" in p:
        url, label = p["code"]
        parts.append(f'  <div class="block reveal">\n    <h2 class="heading-5">Code</h2>\n    <a class="btn ghost button-md" href="{url}"><i class="ph ph-github-logo" aria-hidden="true"></i> {e(label)}</a>\n  </div>')
    elif "code_note" in p:
        parts.append(f'  <div class="block reveal">\n    <h2 class="heading-5">Code and data</h2>\n    <p class="body-3">{e(p["code_note"])}</p>\n  </div>')
    i = PROJECTS.index(p)
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    parts.append(f'  <div class="block reveal">\n    <a class="btn button-md" href="../{nxt["slug"]}/">Next project: {e(nxt["title"])} <i class="ph ph-arrow-right" aria-hidden="true"></i></a>\n  </div>')
    body = f"""<main id="main" class="project">
<article class="wrap narrow">
  <a class="back text-link caption-1" href="{root}#projects"><i class="ph ph-arrow-left" aria-hidden="true"></i> All projects</a>
  <h1 class="heading-2 reveal">{e(p['title'])}</h1>
  <p class="meta caption-2 reveal" style="--d:1">{e(p['meta'])}</p>
  <div class="stats reveal" style="--d:2">
{stats}
  </div>
{chr(10).join(parts)}
</article>
</main>
"""
    return head(f"{p['title']} · Gokul Desu", p["card"], root, f"projects/{p['slug']}/") + nav(root, "projects") + body + footer(root)


def simple(title, desc, path, inner):
    # 404 pages can load from any depth, so they use absolute paths.
    root = "/"
    body = f"""<main id="main" class="project">
<article class="wrap narrow">
{inner}
</article>
</main>
"""
    return head(title, desc, root, path) + nav(root, "") + body + footer(root)


def main():
    (ROOT / "index.html").write_text(index(), encoding="utf-8", newline="\n")
    for p in PROJECTS:
        d = ROOT / "projects" / p["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(project(p), encoding="utf-8", newline="\n")
    (ROOT / "404.html").write_text(simple(
        "Page not found · Gokul Desu", "This page does not exist.", "404.html",
        '  <h1 class="heading-2">Page not found</h1>\n'
        '  <p class="meta body-3" style="margin-top: var(--s-200)">This address has no page. The project list has every page on this site.</p>\n'
        '  <a class="btn button-md" href="/#projects">See the projects <i class="ph ph-arrow-right" aria-hidden="true"></i></a>'),
        encoding="utf-8", newline="\n")
    (ROOT / "privacy.html").write_text(simple(
        "Privacy · Gokul Desu", "What this site collects: nothing.", "privacy.html",
        '  <a class="back text-link caption-1" href="/#projects"><i class="ph ph-arrow-left" aria-hidden="true"></i> All projects</a>\n'
        '  <h1 class="heading-2">Privacy</h1>\n'
        '  <div class="block"><p class="body-3">This site sets no cookies, runs no analytics and has no forms. It stores nothing about visitors.</p></div>\n'
        '  <div class="block"><p class="body-3">The pages load a font from Google Fonts and icons from unpkg. Those services, and GitHub Pages as the host, receive the IP address of each visitor as part of delivering the files.</p></div>'),
        encoding="utf-8", newline="\n")
    print(f"Built index, {len(PROJECTS)} project pages, 404 and privacy.")


if __name__ == "__main__":
    main()
