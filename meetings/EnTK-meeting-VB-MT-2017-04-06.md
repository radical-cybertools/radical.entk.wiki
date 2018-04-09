# EnTK meeting -- VB, MT -- Apr 06 2017

## New actions

* Complete iteration of the state model - High
    * Create flowchart for appmanager as well.
    * Discuss final states of the objects
* Stateful vs stateless entities with examples - High
* Measure mem+time curve with characters in the path
* Performance of N random accesses after the storing the paths

## Current actions

* Flowcharts and state transitions [enqueuer](https://docs.google.com/drawings/d/1ELS0yCtjaCKnofas-0il8TtzaK1IuI6DaGCHrtC9LXI/edit?usp=sharing), [helper](https://docs.google.com/drawings/d/1yAP7wl1T1hHhQOu-BGjoGWTlgvWckYdGmLd3Lj5kILg/edit?usp=sharing), [dequeuer](https://docs.google.com/drawings/d/1fkOACdviNtzVIrZOihGWEVnCZGfQcVBq7yQdv0pMnW0/edit?usp=sharing)
    * Reference: [Proposed Objects](https://docs.google.com/drawings/d/1EQegCyipGnMoCPgrxkQGtcfXcfAU0ntKY1SDmPJd-K8/edit?usp=sharing)
* Discussion regarding DBs!
    * I see two possible requirements for a DB: 1) as part of EnTK design for bookkeeping. 2) princeton usecase. 
    * Path bookeeping in EnTK: I did some initial testing on how much the current simple in-memory dictionary approach to store task path performs. See [this](https://github.com/vivek-bala/radical.entk-0.6/blob/feature/define_states/design_helpers/bookkeeper/plotme.ipynb). 
    * There are two things that need to be "kept" in our "book": 1) pipeline, stage and task states, 2) path to task directories. Both of which are write-once-read-many (WORM) data. We need to discuss whether this should be in memory or in a separate (hosted) DB. 
    * DB requirement in Princeton usecase: They store the 1) path to the data (say raw or synthetic data) that needs to be used by a task 2) its corresponding parameters 3) path to other data that the task might need 4) status on whether the data has been consumed. They have also used in their original simpy to report whether that status succeeded or failed but they will not need that after entk integration.
* Derive exception diagram
* Check literature for fault tolerant systems and their documentation.
* Reliability and crash consistency problem

## Previous work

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