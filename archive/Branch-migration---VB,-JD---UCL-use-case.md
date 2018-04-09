# Notes for Branch migration

## Current branches used for execution and analysis of ESMACS and TIES protocols

| Protocol |    EnTK Branch    |  RP Branch  |  RS Branch  | RU Branch | RA Branch | Purpose | Comments Purpose   |
|----------|-------------------|-------------|-------------|-----------|-----------|---------|--------------------|
| ESMACS   |    feature/gpu    | feature/gpu | feature/gpu |   devel   | -         |Execution| nonMPI multi-thread|
| ESM_NULL | experiment/jdakka |  rc/0.46.3  |  rc/0.46.3  | rc/0.46.3 | -         |Execution|                    |
| ESMACS   |    feature/gpu    | feature/gpu | feature/gpu |   devel   | rc/0.46.3 |Analysis
| ESM_NULL | experiment/jdakka |  rc/0.46.3  |  rc/0.46.3  | rc/0.46.3 | rc/0.46.3 |Analysis |                    |
| TIES     |    feature/gpu    | feature/gpu | feature/gpu |   devel   | -         |Execution| nonMPI multi-thread|
| TIES_Null| experiment/jdakka |  rc/0.46.3  |  rc/0.46.3  | rc/0.46.3 | -         |Execution|                    |
| TIES     |    feature/gpu    | feature/gpu | feature/gpu |   devel   | rc/0.46.3 |Analysis |                    |
| TIES_Null| experiment/jdakka |  rc/0.46.3  |  rc/0.46.3  | rc/0.46.3 | rc/0.46.3 |Analysis |                    |

* Note
    * 'Execution' refers to running the various experiments to generate the profiles
    * 'Analysis' refers to the processing and visualization of the data from the profiles