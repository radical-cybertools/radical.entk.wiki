## New actions

* One queue for each populator and updater. Introduce helper function that moves tasks between the two queues.
* Understand state vs stateless architectures
* All operations need to be atomic. This is needed for robustness. Failure analysis needs to be studied as part of the design, otherwise it will lead to inevitable redesign. E.g. what it tasks are populated into the queue but the state of the tasks is not flipped.
* Given the GIL in python, when is multi-threading acceptable?
* Make sure workload is always passed by reference - this is mandatory to keep memory footprinted down
* Reading - Headfirst OOA&D

## Current actions

* Start implementation of the points discussed up to now: (i) partial, on-the fly DS in memory, (ii) multiple threads to push from/to the DS
* Look into programming models with callback, message queuing, DSLs: What are the pros and cons? Do they answer the same questions?
* Look into failure models - Failure Modes and Effect Analysis (FMEA) (reading)

## Discussion

* Took a crack at the implementation. Following things to note regarding the implementation:
    * Currently, the entire DS is kept in memory (pipes*stages*tasks) and accessed.
    * Current work only concentrates on getting the multiple threads working. Current implementation - [Fig](https://docs.google.com/drawings/d/1yZWT9nGbKy4uD7KMCkvQ8sijHLJ-qaezE8eBTccj15s/edit?usp=sharing), possible target implementation - [Fig](https://drive.google.com/file/d/0Bwzz1oGfwCkaSTRYSF8wT2xKZWs/view?usp=sharing)

* Installation instructions + example

```
cd $HOME
virtualenv $HOME/myenv 
source $HOME/myenv/bin/activate

git clone git@github.com:vivek-bala/radical.entk-0.6.git
cd radical.entk-0.6
git checkout feature/polling_thread
pip install .

# Running the example
cd tests/populate_update_threads/
RADICAL_ENTK_VERBOSE=INFO python runme.py
```




## Previous work

* Plots comparing cpu and memory consumption of using references vs task objects: [Task variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_task_variation.pdf), [Stage variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_stage_variation.pdf), [Pipeline variation](https://github.com/vivek-bala/radical.entk-0.6/blob/master/tests/cpu_memory/compare_performance_objects_vs_references/plot_comparison_pipelines_variation.pdf) [03 March 2017]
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