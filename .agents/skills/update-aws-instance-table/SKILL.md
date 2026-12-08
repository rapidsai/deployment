---
name: update-aws-instance-table
description: "Refresh the GPU instance table on the AWS cloud page (source/cloud/aws/index.md). Use when adding or removing AWS instance types, checking the table against AWS, or working an issue about a stale instance list."
---

# Update the AWS instance table

The table in `source/cloud/aws/index.md` lists the AWS GPU instances we recommend for RAPIDS.
This skill refreshes its rows. The rest of the page stays as it is.

## Steps

1. Read the current table and count its rows.
2. Collect what AWS offers now, using AWS pages as the only sources.
   The [EC2 User Guide page for accelerated computing](https://docs.aws.amazon.com/ec2/latest/instancetypes/ac.html) has the family list and the specs of every size.
   Each family's product page (`https://aws.amazon.com/ec2/instance-types/<family>/`, for example `g6e`) has the advertised GPU memory and names the family it replaces.
   Done when every NVIDIA GPU family on the User Guide page has a keep or drop decision.
3. Pick rows with the [selection rules](#selection-rules).
   Write down a reason for every row you add and every row you remove.
4. Edit the table rows following the [page format](#page-format).
5. Run `python3 .agents/skills/update-aws-instance-table/scripts/aws_specs.py`.
   It prints the User Guide spec under every table row.
   Done when nothing prints MISSING and every row's GPU count, GPU model and memory match AWS, apart from the [known discrepancies](#known-discrepancies).
6. Show the maintainer the old table, the new table, the row count before and after, and the reason for each cut and each addition.
   Wait for their go-ahead before committing, and apply their changes first.
7. Run `pre-commit run --files source/cloud/aws/index.md` and build the docs as described in `CONTRIBUTING.md`.
8. Open the PR from a fork branch with `Closes #N` for the issue.
   List the added and removed rows with their reasons in the PR body.

## Selection rules

- Minimum spec. Every GPU meets the [RAPIDS system requirements](https://docs.rapids.ai/install/#system-req).
- CUDA support. The current RAPIDS packages build for the GPU.
  rapids-cmake sets the targets in `rapids-cmake/cuda/set_architectures.cmake`.
  CUDA 13 builds start at compute capability 7.5, which is why P3 (V100) was dropped even though the documented minimum is 7.0.
- Newest generations. Keep the current and previous generation of each AWS line and drop anything older, even when it still meets the minimum.
  Product pages name the predecessor ("compared to G6 instances").
  In December 2026 the lines were
  - G4dn (T4) → G6 (L4) → G7 (RTX PRO 4500 Blackwell)
  - G5 (A10G) → G6e (L40S) → G7e (RTX PRO 6000 Blackwell)
  - P4d and P4de (A100) → P5 and P5en (H100, H200) → P6 (B200, B300)
- Range. Cover small single GPU instances up to 8 GPU instances.
  List the 1, 4 and 8 GPU sizes of each family where they exist.
  G6 and G7 stop at 4 GPUs, because G6e and G7e cover 8 GPUs with more memory per GPU.
- Single GPU size. Pick the smallest size with roughly 2:1 system memory to GPU memory, the ratio in the [RAPIDS system recommendations](https://docs.rapids.ai/install/#system-recommendations).
  For example g6.4xlarge (64 GiB for a 24 GB GPU) rather than g6.xlarge.
- Out of scope. Fractional GPUs (G6f, Gr6f), non-NVIDIA accelerators (G4ad, DL2q), Graviton with T4G (G5g) and UltraServer-only types (P6e-GB200).
  Gr6 is a high-memory variant of G6 and adds nothing to the table.

## Page format

The change is rows only.
Keep the intro sentence, the column headings and the `80 (GB)` value format exactly as they are.
The page has no notes, admonitions, extra columns or tier labels such as "single GPU" or "enterprise".
Tiers aren't a clean split, so the reasoning behind the choices lives in the PR body.

- Order rows P before G, newest family first, largest size first within a family.
- Inst. Type is the family name, so p5en is P5 and p6-b200 is P6.
- GPU Type is the short model name (L40S, H200, RTX PRO 6000 Blackwell).

## Known discrepancies

- The User Guide lists usable memory for some GPUs (22 GiB for L4, 44 GiB for L40S).
  Use the advertised figure from the product page (24 GB, 48 GB).
- The User Guide gives 2148 GiB total for p6-b300.48xlarge next to 8 x 268 GiB.
  Use 2144, which matches the product page.
- AWS calls the RTX PRO GPUs "Server Edition". The table leaves that suffix off.
