# EnTK meeting - VB, MT - Feb 01 2016

* Performance of lists and sets: [Txt](https://github.com/vivek-bala/docs/blob/master/entk-software/scripts/list_perfs.txt) | [Script](https://github.com/vivek-bala/docs/blob/master/entk-software/scripts/test_lists.py)
* Performance of networkx: [Txt](https://github.com/vivek-bala/docs/blob/master/entk-software/scripts/nx_perfs.txt) | [Script](https://github.com/vivek-bala/docs/blob/master/entk-software/scripts/test_nx.py)

## Discuss

* Some other (well supported, documented) graphing tools: [graph-tool](https://graph-tool.skewed.de/), [igraph](http://igraph.org/)
* Performance comparison: [Link](https://graph-tool.skewed.de/performance) 
* Another comparison: [Link](https://groups.google.com/forum/?hl=en#!topic/networkx-discuss/dZfKl6u7P5A)

*graph-tool has heavy dependencies and has been difficult to install

## Comments

* Graph tools
    * As long as the application (and hence the graph) does not grow extremely large, graph creating time might be less.
    * Will allow us to easily perform algorithm based operations (traversals, etc.)
    * Is much more than current requirements. (preparing to solve a problem that doesn't exist?)
    * Can support DAGs, possibly also cyclic graphs
* Lists, sets
    * Initial observation is that it is faster than the graphing tools.
    * Will require considerable human time in implementing algorithms (might not be bad - allows us to customize algos)
    * Can support DAGs and cyclic graphs

## TODOs

* Investigate lists/sets vs graphing tools [25 Jan 2016]
* Architecture diagram [Image](https://docs.google.com/drawings/d/13CnI6W3vea_oJuk-0glbdgzWr2Opw1ZS2xqub7mCW4w/edit?usp=sharing) [28 Dec 2016]
* Come up with a draft communication diagram [04 Jan 2016]
    * [Class diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaZ2VhSDdiR0FzVWM/view?usp=sharing) 
    * [Allocation/Deallocation](https://drive.google.com/file/d/0Bwzz1oGfwCkaelNkdl9pYmUzTVk/view?usp=sharing) 
    * [Execution](https://drive.google.com/file/d/0Bwzz1oGfwCkaMnN2ZEhfUmlMa1U/view?usp=sharing) 
* Identify events and derive a state model [TBD]
    * Some notes about ExecutionPattern entities and states [Image](https://drive.google.com/file/d/0Bwzz1oGfwCkacE9jZkRPRHV6ZFU/view?usp=sharing)
* Reading: Chapters ~~2, 14, 15, 16~~, 21 (DISTRIBUTED SYSTEMS: Concepts and Design - George Coulouris)

 