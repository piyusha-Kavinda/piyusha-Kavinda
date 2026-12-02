
import os
import math
import json
import random
import urllib.request

USERNAME = "piyusha-Kavinda"
TOKEN = os.environ["GH_TOKEN"]

# Retrieve total commits from GitHub
query = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
    }
  }
}
"""

request = urllib.request.Request(
    "https://api.github.com/graphql",
    data=json.dumps({
        "query": query,
        "variables": {"login": USERNAME}
    }).encode(),
    headers={
        "Authorization": f"Bearer {TOKEN}",
        "Content-Type": "application/json"
    }
)

with urllib.request.urlopen(request) as response:
    data = json.load(response)

commits = data["data"]["user"][
    "contributionsCollection"
]["totalCommitContributions"]

random.seed(42)

# Determine tree growth
depth = (
    2 if commits < 50 else
    4 if commits < 200 else
    6 if commits < 500 else
    8 if commits < 1000 else 9
)

svg = [
    '<svg xmlns="http://www.w3.org/2000/svg" '
    'width="850" height="520" viewBox="0 0 850 520">',
    '<rect width="850" height="520" rx="20" fill="#0d1117"/>',
    '<text x="425" y="38" fill="#7ee787" '
    'font-size="24" text-anchor="middle" '
    'font-family="monospace">My Contribution Tree</text>',
    '<ellipse cx="425" cy="432" rx="190" ry="12" fill="#183429"/>'
]

def branch(x, y, length, angle, level):
    rad = math.radians(angle)

    x2 = x + math.sin(rad) * length
    y2 = y - math.cos(rad) * length

    width = max(1, level * 2)

    color = "#94704A" if level > 2 else "#568B52"

    svg.append(
        f'<line x1="{x}" y1="{y}" '
        f'x2="{x2}" y2="{y2}" '
        f'stroke="{color}" stroke-width="{width}" '
        'stroke-linecap="round"/>'
    )

    if level > 0:
        branch(
            x2, y2, length * 0.73,
            angle - random.uniform(20, 35),
            level - 1
        )

        branch(
            x2, y2, length * 0.73,
            angle + random.uniform(20, 35),
            level - 1
        )
    else:
        # Generate green leaves
        svg.append(
            f'<ellipse cx="{x2}" cy="{y2}" '
            'rx="7" ry="4" fill="#3fb950"/>'
        )

        # Generate cherry blossom flowers
        if commits >= 200 and random.random() < 0.65:
            for i in range(5):
                a = i * 2 * math.pi / 5
                px = x2 + math.cos(a) * 4
                py = y2 + math.sin(a) * 4

                svg.append(
                    f'<circle cx="{px}" cy="{py}" '
                    'r="3.5" fill="#FFB7C5"/>'
                )

            svg.append(
                f'<circle cx="{x2}" cy="{y2}" '
                'r="2" fill="#FFF1A8"/>'
            )

branch(425, 430, 105, 0, depth)

svg.append(
    f'<text x="425" y="470" fill="#7ee787" '
    f'font-size="24" text-anchor="middle" '
    f'font-family="monospace">{commits} Commits</text>'
)

svg.append(
    '<text x="425" y="495" fill="#8b949e" '
    'font-size="14" text-anchor="middle" '
    'font-family="monospace">'
    'Every commit is a step towards growth.'
    '</text>'
)

svg.append("</svg>")

with open("contribution-tree.svg", "w", encoding="utf-8") as file:
    file.write("\n".join(svg))

print(f"Tree generated with {commits} commits.")
