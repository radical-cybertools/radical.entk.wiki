# EnTK meeting - VB, MT - Feb 08 2017

* Iterated Class Diagram - [Link](https://drive.google.com/file/d/0Bwzz1oGfwCkaT3c0OVl2U1lPZEE/view?usp=sharing)
* Performance plots (CPU, Memory)
    * [Task variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/plots/plot_task_variation.pdf)
    * [Stage variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/plots/plot_stage_variation.pdf)
    * [Pipeline variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/plots/plot_pipeline_variation.pdf)
* Raw data, plotting scripts: https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory
* Repo: https://github.com/vivek-bala/radical.entk-0.6

## Comments/ Observations

* Task variation: Both CPU and memory increase with the no. of tasks. Memory consumption reaches 1500MB at 10^6 tasks per stage per pipeline (10^7 tasks is expected to require 15000MB memory)
* Stage variation: Stage variation does not have much effect on CPU or memory consumption.
* Pipeline variation: CPU increases with the no. of pipelines. Memory is not effected. 
* Memory consumption seems to be determined by the number of tasks per stage per pipeline. Makes sense since that's where the data resides. Rest is just distributing over different stages and pipelines.
* CPU consumption varies with number of tasks and pipelines. Construction of these data structures (sets) takes time.
* Why doesn't CPU time vary with number of stages (data structure: list)?
* I can see how we can multithread to avoid some of these caps.

## HPC-workflows Activity

* Send out design document to PSU
* Add adjoint simulations to current workflow [~ 11 Feb 2017]
* Titan: Compile binaries and run current workflow [10 Feb 2017]

## TODOs

* Iterate on class diagram [07 Feb 2017]
* Plot cpu, memory consumption of set-list-set data structure [03 Feb 2017]
* Investigate lists/sets vs graphing tools [25 Jan 2016]
* Architecture diagram [Image](https://docs.google.com/drawings/d/13CnI6W3vea_oJuk-0glbdgzWr2Opw1ZS2xqub7mCW4w/edit?usp=sharing) [28 Dec 2016]
* Come up with a draft communication diagram [04 Jan 2016]
    * [Class diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaZ2VhSDdiR0FzVWM/view?usp=sharing) 
    * [Allocation/Deallocation](https://drive.google.com/file/d/0Bwzz1oGfwCkaelNkdl9pYmUzTVk/view?usp=sharing) 
    * [Execution](https://drive.google.com/file/d/0Bwzz1oGfwCkaMnN2ZEhfUmlMa1U/view?usp=sharing) 
* Identify events and derive a state model [TBD]
    * Some notes about ExecutionPattern entities and states [Image](https://drive.google.com/file/d/0Bwzz1oGfwCkacE9jZkRPRHV6ZFU/view?usp=sharing)
* Reading: Chapters ~~2, 14, 15, 16~~, 21 (DISTRIBUTED SYSTEMS: Concepts and Design - George Coulouris)