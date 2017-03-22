# EnTK meeting VB, MT Mar 15 2017

## New actions

* Iterate on the state diagram - flowchart + states side-by-side
* Appmanager interfaces with two queues; Workload manager interfaces with these two queues
* Workload contains a set of tasks that can be executed concurrently
* Some more design and code refinement in terms of OOD

## Current actions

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
* Derive exception diagram
* Check literature for fault tolerant systems and their documentation.
* Reliability and crash consistency problem


## Previous work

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