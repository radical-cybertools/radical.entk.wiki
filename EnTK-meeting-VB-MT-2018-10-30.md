# EnTK meeting -- VB, MT -- Oct 30 2018

## New actions

* Consider software-x paper for EnTK
* Add noise to the executor: workload noise and system noise

## Current actions

* BMS paper -- arxiv updated
* Proposal submitted - Defense at 2pm E on 08 Nov 2018
    * Working on presentation -- draft on ~~Sunday, 28 October 2018~~ Tuesday, 30 October 2018
    * Committee member requested slides one week in advance (01 Nov 2018)
* [Earthcube meeting presentation](https://docs.google.com/presentation/d/1tejJwj41NmXYc2by-e7RP3JWhGeQ70-R6qJ-00PTZsM/edit?usp=sharing): Will release today (30 October 2018)
    * Can get input from PSU and PU(?)
    * Weekly meeting tomorrow?
* Simulator/Calculator
    * Repo: https://github.com/vivek-bala/EM_simulator
    * [UML repo](https://repository.genmymodel.com/b.vivek91/Calculator): Preliminary design through Class and Sequence diagram, restructuring code
* [ExTASY-bpti](https://github.com/radical-collaboration/extasy-bpti/tree/feature/entk-0.7): Testing the code on Bluewaters, several things missing, adding more effort
* Read through top 3 software-x downloaded papers

## Previous work

* IPDPS 2019 paper - Submitted
    * Experiment status at https://github.com/radical-collaboration/adaptive-bms-paper/wiki/Experiments-for-IPDPS-2019
* Proposal iterated - feedback
* ORTE on Titan - working but unstable
* IPDPS 2019 paper
    * Experiment status at https://github.com/radical-collaboration/adaptive-bms-paper/wiki/Experiments-for-IPDPS-2019 (SJ reviewed)
    * First three sets of experiments done on BW
    * Task count experiment with non-mpi completed, possibly needs to be repeated
    * Task count experiment with mpi tasks pending. Cause -> changes required in RP and ORTE, ustability of RP/ORTE
    * Experiment data upload to https://github.com/radical-experiments/adap-bms-exps-ipdps18
* EnTK
    * Oct release ([0.7.6](https://github.com/radical-cybertools/radical.entk/issues?q=is%3Aopen+is%3Aissue+milestone%3A0.7.6)) pending. 
    * Two tickets in higher demand. Plan is to release 0.7.6 by the end of weekend
* [Notes](https://docs.google.com/document/d/195LgPfo5GsBte3Jd3hthVEJVLAm0EvF-5uKNtFxWjQw/edit) based on discussion with Arvind
* Summit-dev [notes](https://docs.google.com/document/d/1agHgUbhR8n8ajH24B4l54722IdnByYqp9lwSoU0HJYA/edit)
* Earthcube [report](https://docs.google.com/document/d/1Tp3g6vOFVPB0JhqOJ6XJaDdHwP5olQLoTQtyOtSLx3k/edit)
* EnTK 0.7.4 released
    * Includes bug fixes and increased test coverage
    * Does not include lfs+tagging since it is under testing in RP and not released. In EnTK, all lfs+tagging capabilities have unit tests.
    * Note that previous test coverage on codecov will be higher since that is for devel that includes lfs+tagging
* EnTK 0.7.0 release (Milestone: https://github.com/radical-cybertools/radical.entk/milestone/8)
    * GPU features merged and tested
    * Adaptivity features merged and tested
    * Major documentation rework
    * ~95 tests, 78% test coverage currently
    * What about logos for all our RCT tools?
* Working on proposal - Iterating
* EnTK
    * 0.6.2 released ([tickets](https://github.com/radical-cybertools/radical.entk/milestone/6?closed=1))
    * 0.6.3 released ([tickets](https://github.com/radical-cybertools/radical.entk/milestone/7))
* BMS paper [Rejected]
    * Iterated and push to arxiv
    * [SC18 reviews](https://docs.google.com/document/d/1m3PqLjHKGJlJLUbjnJdkhuUF37vMb8JQlhb7ZCvyw4A/edit)
    * Second round due on May 30
* IPDPS
    * paper to be updated on arxiv
    * [Poster draft](https://docs.google.com/presentation/d/1BIPnSyo9Nfx4t_xYIkK_rwD59aoBhkbNBcyRB96uF9s/edit?usp=sharing)
    * [Presentation](https://docs.google.com/presentation/d/1ZyBBZXf9wCuSwrautz02MphC1dacxLaUbfPu_-wtvb0/edit?usp=sharing)
* [PSU visit notes](https://docs.google.com/document/d/1uYtPy_VqoZ24JeU8qgTIUVzCmoCN35gSXFCQpqKXYP0/edit#heading=h.ybywy68jfmuj)
* BMS paper
    * Iterated on section related work, application adaptivity and EnTK
    * Working on experiments
    * Travis added validation and adaptivity experiment plots
        * experiment setup + description pending
        * iteration on use case section pending
    * Experiments: https://github.com/radical-experiments/adaptive-bms-experiments
    * Paper: https://github.com/radical-collaboration/adaptive-bms-paper
* IPDPS 2018: Camera ready version submitted
* EnTK 0.6.1 released
* IPDPS 2018
    * Application for [PhD forum](http://www.ipdps.org/ipdps2018/2018_phd_forum.html) due Feb 15 [DONE]
* Adaptive BMS paper
    * Code development [DONE]
    * Expanded Ensemble (EE) script with new EnTK to be created and handed over to Travis [DONE]
    * Experiments repo: https://github.com/radical-experiments/adaptive-bms-experiments
    * Paper repo: https://github.com/radical-collaboration/adaptive-bms-paper
* Work on BB paper - paused
* IPDPS 2017 paper submitted
* Iterations on paper - requirements, usecase descriptions, experiments - first pass
    * Working on Design currently, next related work
    * Link: https://docs.google.com/document/d/1mX_Z5Nto-nJerRKFF-EyiUhQJKDKA_7aCKrBz8GGlUo/edit#
* Started experiments for 5.2.2.2 and 5.2.2.4
    * Discuss draft plot
    * 5.2.2.2 - https://github.com/radical-experiments/entk-experiments/tree/master/exp-5-2-2-2
    * 5.2.2.4 - https://github.com/radical-experiments/entk-experiments/tree/master/exp-5-2-2-4
* Working on non-fatal bug in 0.6
    * At 256 tasks, there seems to be a pause in execution for about 180 seconds. I believe this is because of the communication model between threads/procs and the master.
    * Current model: https://docs.google.com/drawings/d/1IrlJJlzgYJYjhqoKgAiYuKovMe6YgSYWD3lXG4jm2JA/edit
* Once bug is fixed, send out testing matrix with the following instructions:
    * Testing instructions
    * How to make edits to the documentation
    * How to make edits to the code
    * Time for testing: 1 week, Time for code review: 2-4 weeks
* Iterations on paper + started with experiment 5.2.2
    * Will work on design and implementation this week
* HPC-workflows open issues:
    * waiting for Weiming to confirm output
    * waiting for Youyi to debug pypaw issue
    * Rhea ticket open
    * RP CU desc branch to be tested
* v0.6 documentation: API reference + tests section are currently broken. Debugging as to why they changed.
* Ongoing: Documentation of all exceptions + code improvement (+ comments) towards code review
    * Link: http://radicalentk-06.readthedocs.io/en/fix-improve_code_doc/
    * Current devel: http://radicalensemblemd.readthedocs.io/en/devel/ : Due 7/27/2017
* Probes to measure communication time: Done.
* Work on analytics to generate necessary dataframes - currently creating profiler in entk ~(2 hours - can get durations)
    * Directly using analytics seems a bit more work. From this integration point of view, it will good to get an list of requirements from radical.entk.utils (similar to radical.pilot.utils). For example, there is not JSON file in EnTK only csv files.
* TODO: test re-invoking terminated processes/threads to check for correct continuity ~( 1 hr): Due 7/27/2017
* VB to test replication of issue on Rhea and Stampede2: Can reproduce on Rhea, waiting for ORNL to fix bizzare permission issue (done). Waiting for Youyi to confirm issue on Stampede.
* HPC-workflows open issues: waiting for Weiming to confirm output, Rhea ticket open, RP CU desc issue open
* Discuss presentations + tutorials. Map groups to EnTK versions
    * Current EnTK master (0.4) uses RP master
    * Current EnTK devel (0.5) uses RP devel
    * New EnTK (0.6) uses RP devel
    * Groups: PU, PSU (ideally 0.6) | UCL (ideally 0.5) | ORNL (new) (ideally 0.5) | Michael Shirts (Colorado)
* Profile file for each process as opposed to each component (~1-2 hr) - fixed
* Synchronizer fixed - had to step back a few steps and re-implement
* Fix unit test failure and added regression test on localhost (all on Travis - https://travis-ci.org/vivek-bala/radical.entk-0.6)
* Profiling added - logs both state assignments and events
    * Events logged: https://github.com/radical-cybertools/radical.ensemblemd/wiki/Event-logging-in-EnTK
    * States logged: https://docs.google.com/drawings/d/1HojxilremQuk6xAPmLG9F9uFjSChiYfjkrpWJu-QeRA/edit?usp=sharing
* Updated Class diagram: https://raw.githubusercontent.com/vivek-bala/radical.entk-0.6/arch/v0.6/docs/UML/entk_v2_nodb/class%20diagram.png
* Updated sequence diagram: https://raw.githubusercontent.com/vivek-bala/radical.entk-0.6/arch/v0.6/docs/UML/entk_v2_nodb/sequence%20diagram_v2.png
* Test case for state order added
* Tested on Titan
* Prototype design changes to make processes completely stateless - Stateful entities to be handled only by the application manager
    * [Data movement](https://docs.google.com/drawings/d/1svgUXvw9wg8NqYs8Y63NmFzsbCtrsaOm5w-_OsEDzBM/edit?usp=sharing)
    * [Flowchart](https://docs.google.com/drawings/d/1pGhv6CrOMRm15LPaUe46m_27294pLLSVrtokhTAZjNo/edit?usp=sharing)
    * [Class Diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaTG5lRm9PczJqZW8/view?usp=sharing)
    * [Sequence Diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkadTlhalBhQ1lKR0E/view?usp=sharing)
    * Prototype not yet finished
* Another design is to avoid all this communication between processes and threads. Use a local DB with which the appmanager process and execution manager process interacts with.
* Benchmark performance pipes instead of queues
    * [Pipes](https://github.com/vivek-bala/radical.entk-0.6/blob/master/design_helpers/procs_throughput/notebooks/analyzer-pipes.ipynb)
    * [Queues](https://github.com/vivek-bala/radical.entk-0.6/blob/master/design_helpers/procs_throughput/notebooks/analyzer-fixed-task-3.ipynb)
* Benchmark performance of rabbitmq
    * [Notebook](https://github.com/vivek-bala/radical.entk-0.6/blob/feature/mq/design_helpers/mq/rabbitmq/plotme.ipynb)
* Benchmark performance of queues on a smaller VM to see if the optimal point moves from (8,8,8)
* Add sequence diagram for the process's activities
* Look at the memory consumption for 16,16,16 32,32,32.
* Look at memory consumption as a function of the size of tasks
* Look at memory consumption as a function of the number of tasks
* Presentation+demo to be stable by T-48hrs.
* UMLs:
    * [Usecase diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaVjNqcnpEMElxN28/view?usp=sharing)
    * [Flowchart](https://docs.google.com/drawings/d/1LN2JJcBhK4OKq63OFvL7k1i8jp5nHeMnx74LQa-mmVs/edit?usp=sharing)
    * [Class Diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkacWQ5OVpNYnlWNnM/view?usp=sharing)
    * [State diagram](https://docs.google.com/drawings/d/1sTzMuIgN0rFRjYOIb6ugDb39khaGf9ZJ5gxXwxG0Tgg/edit?usp=sharing)
    * [Sequence diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaaE5meXAzTmpKY1U/view?usp=sharing)
* Failure model
    * All processes rollback upon failure (extensive use of try-exception blocks)
    * Upon failure of process, the process can be started as the processes are stateless
    * If the master process fails, the process has to be manually started again but recover the states of the stateful objects from the database.
* Process throughput plots with TTC, Memory consumption, Queue size (bytes) [Link](https://github.com/vivek-bala/radical.entk-0.6/blob/test/threading_throughput/design_helpers/procs_throughput/analyzer.ipynb)
    * Observe TTC and memory consumption
* Prototype with unit tests - High [Ongoing]
    * Will have a demo scripts to present execution and failure handling*.
* Prepare presentation for internal meeting. [Link](https://docs.google.com/presentation/d/13BaLTEc2gR3nWhKuRSWW-4Tza5LkTiW8laN1MfbLqu8/edit?usp=sharing)
* Add q size and memory consumption to the throughput plot
    * Plots discussed were for incorrect data type - a string was used (instead of a EnTK Task) as the data that was pushed and pulled
    * Fixed plots: [Link](https://github.com/vivek-bala/radical.entk-0.6/blob/test/threading_throughput/design_helpers/procs_throughput/analyzer.ipynb)
    * Repeat experiments to get average, error bars: The plots were getting too crowded so avoided this for now. Can individually check for each trial and verify similarity.
* First draft of SRS
* Check out how hyperthreading is working with python queues [Pending]
* Goal is to a) have push rate = pop rate and b) when pop is blocked due to overflow at emanager, find the maximum queue size possible
    * Check how/when the python queue caps / handles overflow
* Complete iteration of the state model - High
    * Create flowchart for appmanager as well.
    * Discuss final states of the objects (pending in flowchart)
    * [Link](https://docs.google.com/drawings/d/1LN2JJcBhK4OKq63OFvL7k1i8jp5nHeMnx74LQa-mmVs/edit?usp=sharing)
* Stateful vs stateless entities with examples - High
    * Stateful entity: Pipeline, Stage, Task
    * Stateless entity: Enqueuer, Dequeuer, Helper/Emanager threads, AppManager. If threads fail, new threads are started in their place since the stateful entities are still in memory. If AppManager crashes, the state of stateful entities has to be restored from some backup (on FS or DB).
* Follow up tests on the bookkeeper [Link](https://github.com/vivek-bala/radical.entk-0.6/blob/master/design_helpers/bookkeeper/plotme.ipynb)
    * Measure mem+time curve with characters in the path
    * Performance of N random accesses after the storing the paths
* Testing the task throughput when using processes (Pusher/Enqueuer, Puller/Dequeuer) [Link](https://github.com/vivek-bala/radical.entk-0.6/blob/master/design_helpers/procs_throughput/analyzer.ipynb)
    * Box 5: Varying number of pusher procs, constant number of puller procs (1) and number queues
    * Box 6: Varying number of puller procs, constant number of pusher procs and number queues
    * Box 7: Varying number of pusher procs, constant number of puller procs (2) and number queues
    * Box 8: Number of queues = number of puller procs = number of pusher procs
* Flowcharts and state transitions [enqueuer](https://docs.google.com/drawings/d/1ELS0yCtjaCKnofas-0il8TtzaK1IuI6DaGCHrtC9LXI/edit?usp=sharing), [helper](https://docs.google.com/drawings/d/1yAP7wl1T1hHhQOu-BGjoGWTlgvWckYdGmLd3Lj5kILg/edit?usp=sharing), [dequeuer](https://docs.google.com/drawings/d/1fkOACdviNtzVIrZOihGWEVnCZGfQcVBq7yQdv0pMnW0/edit?usp=sharing)
    * Reference: [Proposed Objects](https://docs.google.com/drawings/d/1EQegCyipGnMoCPgrxkQGtcfXcfAU0ntKY1SDmPJd-K8/edit?usp=sharing)
* Discussion regarding DBs!
* Derive exception diagram
* Check literature for fault tolerant systems and their documentation.
* Reliability and crash consistency problem
* [Class diagram](https://github.com/vivek-bala/radical.entk-0.6/blob/master/docs/UML/class_diagram.png)
* Iterate on the sequence diagram [DONE]
    * [Execution sequence](https://github.com/vivek-bala/radical.entk-0.6/blob/master/docs/UML/sequence_diagram.png)
* Derive state model - unscheduled, scheduled, executing and done [DONE]
    * [State diagram](https://github.com/vivek-bala/radical.entk-0.6/blob/master/docs/UML/state_diagram.png) (tasks, stages and pipelines)
* Implement atomicity of all the operations - try-exception-finally. Rollback on exception [DONE]
* Create unit test and run it for every function [DONE]
    * Added pytests that check for 1) type errors, 2) value errors and 3) thread start and terminate functionality
    * [Integrated with travis](https://travis-ci.org/vivek-bala/radical.entk-0.6)
* Determine stateless and stateful entities
    * Stateful - Tasks, Stages, Pipelines
    * Stateless - AppManager
* Design, implementation changes and reiteration of sequence diagram [15 March 2017]
* Plots comparing cpu and memory consumption of using references vs task objects: [Task variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_task_variation.pdf), [Stage variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_stage_variation.pdf), [Pipeline variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_pipelines_variation.pdf) [03 March 2017]
* Iterate over cpu and memory consumptions plots - [2D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/plots-2D), [3D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/plots-3D) [15 Feb 2017]
* Iterate on class diagram [07 Feb 2017]
* Plot cpu, memory consumption of set-list-set data structure [03 Feb 2017]
* Investigate lists/sets vs graphing tools [25 Jan 2016]
* Architecture diagram [Image](https://docs.google.com/drawings/d/13CnI6W3vea_oJuk-0glbdgzWr2Opw1ZS2xqub7mCW4w/edit?usp=sharing) [28 Dec 2016]
* Come up with a draft communication diagram [04 Jan 2016]
    * Files, diagrams below
* Identify events and derive a state model [TBD]
    * Some notes about ExecutionPattern entities and states [Image](https://drive.google.com/file/d/0Bwzz1oGfwCkacE9jZkRPRHV6ZFU/view?usp=sharing)

## Reading list

* Chapters ~~2, 14, 15, 16~~, 21 (DISTRIBUTED SYSTEMS: Concepts and Design - George Coulouris)
* Principles of Model Checking
* Failure modes and effect anaylsis
* Headfirst OOAD

## Related files/documents

* [EnTK proposed objects](https://drive.google.com/file/d/0Bwzz1oGfwCkaRTc4b1E3UDd1amM/view?usp=sharing)
* [Class diagram](https://github.com/vivek-bala/radical.entk-0.6/blob/master/docs/UML/class_diagram.png)
* [Execution sequence](https://github.com/vivek-bala/radical.entk-0.6/blob/master/docs/UML/sequence_diagram.png)
* [State diagram](https://github.com/vivek-bala/radical.entk-0.6/blob/master/docs/UML/state_diagram.png) (tasks, stages and pipelines)
* [Architecture diagram](https://docs.google.com/drawings/d/13CnI6W3vea_oJuk-0glbdgzWr2Opw1ZS2xqub7mCW4w/edit?usp=sharing)
* Graphs - [2D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/all_data_objects/plots-2D), [3D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/all_data_objects/plots-3D)
* Raw data, plotting script (ipynb) - [Link](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory)
* Software design idea - [Fig](https://drive.google.com/file/d/0Bwzz1oGfwCkaSTRYSF8wT2xKZWs/view?usp=sharing)
* First internal presentation [Link](https://docs.google.com/presentation/d/13BaLTEc2gR3nWhKuRSWW-4Tza5LkTiW8laN1MfbLqu8/edit?usp=sharing)