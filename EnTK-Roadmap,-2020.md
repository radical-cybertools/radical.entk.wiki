Agenda
-------
- Known issues
   - open tickets
- Features/enhancements/performance
   - RabbitMQ overhead
- User support
   - Deployment
   - error handling
   - analytics
- Testing

Milestones
------------
- 1 month - [August Release](../../milestone/19)
- 3 months - [October Release](../../milestone/21)
- 6 months - [January Release](../../milestone/24)

TODO - Issues
---------------
- 45 open tickets 
  - 16 bugs
    - 1month: 
      - failure to submit job on comet_ssh [#419](../../issues/419)
      - more than 68 cpus cannot be utilized on stampede2 [#416](../../issues/416)
    - 3months:
      - pytest never finishes when running locally [#436](../../issues/436)
      - Key tag not in schema [#429](../../issues/429) **Ioannis**
    - 6months: 
      - delay between stages [#439](../../issues/439)
      - EnTK forks which breaks the RU ZMQ layer [#428](../../issues/428)
      - unexpected keyboardinterrupt messages [#426](../../issues/426)
      - deadlock during `rp.umgr` creation #421, EnTK deadlock on non-trivial pipeline counts. Replica Exchange [#410](../../issues/410) 
      - `_` special character is not allowed in names of Pipeline, Stage, and Task; failing data sharing [#392](../../issues/392)
      - do not pollute user dir [#380](../../issues/380)
    - parked issues [#333](../../issues/333), [#321](../../issues/321), [#255](../../issues/255) 
  - 9 features/enhancement
    - 1 month
      - purge `radical.ensemblemd` from pypi [#430](../../issues/430)
      - missing type check on RMQ port (and probably other parameters) [#362](../../issues/362)
    - 3 months
      - AppManager non-blocking run and callbacks [#405](../../issues/405)
    - 6 months
      - configuring RabbitMQ as a docker image [#414](../../issues/414)
      - move heartbeat into its own thread (task manager) [#327](../../issues/327)
    - parked [#320](../../issues/320), [#269](../../issues/269), [#243](../../issues/243), [#212](../../issues/212)
  - 6 documentation
    - 1month
      - [#442](../../issues/442), [#441](../../issues/441), [#440](../../issues/440), [#437](../../issues/437), [#431](../../issues/431), [#401](../../issues/401)

Test
------
- travis/unit tests/coverage

Use Cases (random order)
---------------------------
- HPC Workflow (Princeton, PSU)
- Extasy (Rice)
- NAMD-EnTK (ASU)
- COVID-19 (ANL)
- DeepDriveMD (ANL)
- Harel (Cornell)
- INSPIRE (UCL)
- FACTS (Rutgers)

Platform Support
----------------
- Lassen at LLNL
- SuperMUC at UCL
- Longhorn at TACC
- Theta at ANL
- and so on

Performance
------------
- data staging
- multiple pipelines e.g. 5k