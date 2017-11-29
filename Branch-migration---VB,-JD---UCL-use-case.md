# Notes for Branch migration

## Current branches used for execution and analysis of ESMACS and TIES protocols

| Protocol |    EnTK Branch    |  RP Branch  |  RS Branch  | RU Branch |  Purpose  |
|----------|-------------------|-------------|-------------|-----------|-----------|
|  ESMACS  | experiment/jdakka |  rc/0.46.3  |  rc/0.46.3  | rc/0.46.3 | Execution |
|  ESMACS  |    feature/gpu    | feature/gpu | feature/gpu |   devel   | Execution |
|  ESMACS  |        ?          |     ?       |      ?      |     ?     | Analysis  |
|  ESMACS  |        ?          |     ?       |      ?      |     ?     | Analysis  |
|  TIES    | experiment/jdakka |  rc/0.46.3  |  rc/0.46.3  | rc/0.46.3 | Execution |
|  TIES    |    feature/gpu    | feature/gpu | feature/gpu |   devel   | Execution |
|  TIES    |        ?          |     ?       |      ?      |     ?     | Analysis  |
|  TIES    |        ?          |     ?       |      ?      |     ?     | Analysis  |

* Note
    * 'Execution' refers to running the various experiments to generate the profiles
    * 'Analysis' refers to the processing and visualization of the data from the profiles