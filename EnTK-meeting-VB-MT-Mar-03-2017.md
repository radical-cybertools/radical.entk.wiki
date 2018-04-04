# EnTK meeting - VB, MT - Mar 03 2017

## Notes

* The objects need to be parsed by some thread/process that (algorithmically) creates the segment of the DS that needs to be executed next.
* The objects need to have a specific representational format. Once we define this, we do not need to worry about how the user writes/loads this as long as the format is met.
* Callbacks and/or message queues might help in adaptive/dynamic applications, when task objects depend on output of some intermediate results.
* Need to think as a programmer what another programmer needs: How is the execution of a pipeline of stages or tasks programmed?
* Look into programming models with callback, message queuing, DSLs: What are the pros and cons? Do they answer the same questions?
* (Compact) representation of the matrix
* What happens if there 1 pipeline with 1 stage and 1 task and the user waits for its result to decide whether to start N pipelines (of stages of tasks) based on the output of the first task?
* If we have the state model + time stamps, we can save the execution pattern of the application and even replay/animate it!

## New Actions

* DS, dictionary table needs to be created on the fly since we don't need the entire DS in memory all the time.
* Look into programming models with callback, message queuing, DSLs: What are the pros and cons? Do they answer the same questions?

## Current actions

* Explore matrix/data structure(DS) population methods. Consider the worst case:
    * heterogeneous pipelines, stages, tasks 
    * all determined at runtime
* Explore matrix/DS traversal methods
* Look into failure models

## Discussion points

* Current DS: Set of lists of sets 
* In the worst and average case:
    * adding a new pipeline to the pipeline set = O(1) (http://stackoverflow.com/questions/3949310/how-is-set-implemented)
    * **appending** a new stage the stage list = O(1) (https://wiki.python.org/moin/TimeComplexity)
    * adding a new task to the task set = O(1)

* In worst and average case, the number of data "slots" of the DS to be filled = **Number of pipelines * Number of stages per pipeline * Number of tasks per stage per pipeline** (this is really the total number of tasks in the application). This is the minimum number of operations we need to do.

* Size of the DS depends on the objects/values in these data "slots" that represent tasks. In most cases, although the total number of tasks can be huge, the number of unique tasks is small, i.e. many tasks are likely to have the same description. One goal is to take advantage of this information.
    * Idea: In addition to our DS, we have a dictionary that holds unique task descriptions. Upon creation of a task object by the user, the object is compared to see if it already exists in our dictionary. If false, 1) it is assigned a *uid* and added to the dictionary along with its *uid* and 2) the *uid* is assigned to the appropriate "slot" in the DS. If true, 1) the correct *uid* is determined by seeking into the dictionary and 2) the *uid* is assigned to the appropriate "slot" in the DS.
    * Reason/advantage: Saving the task objects directly in the DS can make it quite data-heavy. If the task object is about 10KB, 10^6 task objects is ~1GB (which is what we saw in our earlier plots where the memory consumption reached 1.5GB). Using alphanumeric uids (~62 possibilities) as reference to unique task objects, 10^6 unique objects can be represented uids with 4 characters. With 5 characters, we can represent 9.2*10^8 unique objects. In most cases, number of unique objects will be maximum O(10). This will drastically bring the size of the DS down (even though we have an extra dictionary). 
    * Note: The above point discussed the advantage mostly in terms of permutations. In terms of the memory: The size of the DS = **Number of pipelines * Number of stages per pipeline * Number of tasks per stage per pipeline * size of the uids** or **Total number of task objects * size of the uids**. If the size of the DS is limited to 1GB and size of the (5-char) uids is 40 B, the number of task objects is ~ 2.5*10^7.

* Plots comparing cpu and memory consumption of using references vs task objects: [Task variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_task_variation.pdf), [Stage variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_stage_variation.pdf), [Pipeline variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_pipelines_variation.pdf)

## Floating ideas

* Push/pull threads - [Fig](https://drive.google.com/file/d/0Bwzz1oGfwCkaSTRYSF8wT2xKZWs/view?usp=sharing)

## Previous work

* Iterate over cpu and memory consumptions plots - [2D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/plots-2D), [3D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/plots-3D) [15 Feb 2017]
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

## Reading list

* Chapters ~~2, 14, 15, 16~~, 21 (DISTRIBUTED SYSTEMS: Concepts and Design - George Coulouris)
* Principles of Model Checking
* Failue modes and effect anaylsis

## Related files/documents

* [EnTK proposed objects](https://drive.google.com/file/d/0Bwzz1oGfwCkaRTc4b1E3UDd1amM/view?usp=sharing)
* [Class diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaZ2VhSDdiR0FzVWM/view?usp=sharing) 
* [Allocation/Deallocation](https://drive.google.com/file/d/0Bwzz1oGfwCkaelNkdl9pYmUzTVk/view?usp=sharing) 
* [Execution](https://drive.google.com/file/d/0Bwzz1oGfwCkaMnN2ZEhfUmlMa1U/view?usp=sharing)
* [Architecture diagram](https://docs.google.com/drawings/d/13CnI6W3vea_oJuk-0glbdgzWr2Opw1ZS2xqub7mCW4w/edit?usp=sharing) 
* Graphs - [2D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/all_data_objects/plots-2D), [3D plots](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory/all_data_objects/plots-3D)
* Raw data, plotting script (ipynb) - [Link](https://github.com/vivek-bala/radical.entk-0.6/tree/master/tests/cpu_memory)
* Software design idea - [Fig](https://drive.google.com/file/d/0Bwzz1oGfwCkaSTRYSF8wT2xKZWs/view?usp=sharing)