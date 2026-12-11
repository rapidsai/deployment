"""Print AWS's own specs next to each row of the AWS instance table.

Usage: python3 aws_specs.py [path/to/source/cloud/aws/index.md]

Reads the instance names from the table, fetches the EC2 User Guide page
for accelerated computing instances and prints the matching spec row for
each one. Rows AWS doesn't list are marked MISSING. Standard library only.
"""

import html
import re
import sys
import urllib.request

AC_URL = "https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html"


def cells(row):
    raw = re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, flags=re.S)
    return [" ".join(html.unescape(re.sub(r"<[^>]+>", "", c)).split()) for c in raw]


def aws_specs():
    req = urllib.request.Request(AC_URL, headers={"User-Agent": "Mozilla/5.0"})
    page = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
    specs = {}
    for table in re.findall(r"<table.*?</table>", page, flags=re.S):
        rows = [cells(r) for r in re.findall(r"<tr.*?</tr>", table, flags=re.S)]
        if rows and "Accelerator memory" in rows[0]:
            header = rows[0]
            for r in rows[1:]:
                if r:
                    specs[r[0]] = dict(zip(header, r, strict=False))
    return specs


def table_instances(path):
    names = []
    for line in open(path, encoding="utf-8"):
        cols = [c.strip() for c in line.strip().strip("|").split("|")]
        if line.startswith("|") and len(cols) > 2 and cols[0] == "AWS":
            names.append((cols[2].replace("\\.", "."), cols[3:]))
    return names


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "source/cloud/aws/index.md"
    specs = aws_specs()
    if not specs:
        sys.exit(f"No accelerator table found at {AC_URL}")
    for name, ours in table_instances(path):
        aws = specs.get(name)
        print(f"{name}\n  table: {' | '.join(ours)}")
        if aws is None:
            print("  aws:   MISSING from the EC2 User Guide")
        else:
            print(
                f"  aws:   {aws.get('Accelerators')} | {aws.get('Accelerator memory')}"
                f" | {aws.get('vCPUs')} vCPU | {aws.get('Memory (GiB)')} GiB RAM"
            )


if __name__ == "__main__":
    main()
