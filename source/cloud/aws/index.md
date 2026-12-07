---
short_title: "AWS"
review_priority: "index"
html_theme.sidebar_secondary.remove: true
---

# Amazon Web Services

```{include} ../../_includes/menus/aws.md

```

NVIDIA CUDA-X libraries for data science can be deployed on Amazon Web Services (AWS) in several ways. See the
[list of accelerated instance types](https://aws.amazon.com/ec2/instance-types/) below:

| Cloud <br> Provider | Inst. <br> Type | Inst. <br> Name   | GPU <br> Count | GPU <br> Type          | xGPU <br> RAM | xGPU <br> RAM Total |
| :------------------ | --------------- | ----------------- | -------------- | ---------------------- | ------------- | ------------------: |
| AWS                 | P6              | p6-b300\.48xlarge | 8              | B300                   | 268 (GB)      |           2144 (GB) |
| AWS                 | P6              | p6-b200\.48xlarge | 8              | B200                   | 179 (GB)      |           1432 (GB) |
| AWS                 | P5              | p5en\.48xlarge    | 8              | H200                   | 141 (GB)      |           1128 (GB) |
| AWS                 | P5              | p5\.48xlarge      | 8              | H100                   | 80 (GB)       |            640 (GB) |
| AWS                 | P5              | p5\.4xlarge       | 1              | H100                   | 80 (GB)       |             80 (GB) |
| AWS                 | G7e             | g7e\.48xlarge     | 8              | RTX PRO 6000 Blackwell | 96 (GB)       |            768 (GB) |
| AWS                 | G7e             | g7e\.24xlarge     | 4              | RTX PRO 6000 Blackwell | 96 (GB)       |            384 (GB) |
| AWS                 | G7e             | g7e\.8xlarge      | 1              | RTX PRO 6000 Blackwell | 96 (GB)       |             96 (GB) |
| AWS                 | G7              | g7\.24xlarge      | 4              | RTX PRO 4500 Blackwell | 32 (GB)       |            128 (GB) |
| AWS                 | G7              | g7\.4xlarge       | 1              | RTX PRO 4500 Blackwell | 32 (GB)       |             32 (GB) |
| AWS                 | G6e             | g6e\.48xlarge     | 8              | L40S                   | 48 (GB)       |            384 (GB) |
| AWS                 | G6e             | g6e\.12xlarge     | 4              | L40S                   | 48 (GB)       |            192 (GB) |
| AWS                 | G6e             | g6e\.4xlarge      | 1              | L40S                   | 48 (GB)       |             48 (GB) |
| AWS                 | G6              | g6\.12xlarge      | 4              | L4                     | 24 (GB)       |             96 (GB) |
| AWS                 | G6              | g6\.4xlarge       | 1              | L4                     | 24 (GB)       |             24 (GB) |

```{toctree}
---
hidden: true
---
ec2
ec2-multi
eks
ecs
sagemaker
```
