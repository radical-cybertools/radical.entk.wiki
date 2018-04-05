# EnTK meeting - VB, MT

## New set of EnTK objects

* EnTK application = set of (individually) iterating pipelines
* EnTK pipeline = sequence of stages
* EnTK stage = set of tasks to be executed
* [Image](https://drive.google.com/file/d/0Bwzz1oGfwCkaRTc4b1E3UDd1amM/view?usp=sharing)


## Discuss

* Can we support DAGs? Can we show/prove DAG properties? 
* The application could be cyclic - so cannot strictly bind to DAG approaches.
* How do we store above objects? J3D Matrix? JSON? [JSON-LD](http://json-ld.org/spec/latest/json-ld/#design-goals-and-rationale) (need to investigate more)?


## TODOs

* Architecture diagram [Image](https://docs.google.com/drawings/d/13CnI6W3vea_oJuk-0glbdgzWr2Opw1ZS2xqub7mCW4w/edit?usp=sharing) [28 Dec 2016]
* Come up with a draft communication diagram [04 Jan 2016]
    * [Class diagram](https://drive.google.com/file/d/0Bwzz1oGfwCkaZ2VhSDdiR0FzVWM/view?usp=sharing) 
    * [Allocation/Deallocation](https://drive.google.com/file/d/0Bwzz1oGfwCkaelNkdl9pYmUzTVk/view?usp=sharing) 
    * [Execution](https://drive.google.com/file/d/0Bwzz1oGfwCkaMnN2ZEhfUmlMa1U/view?usp=sharing) 
* Identify events and derive a state model [TBD]
    * Some notes about ExecutionPattern entities and states [Image](https://drive.google.com/file/d/0Bwzz1oGfwCkacE9jZkRPRHV6ZFU/view?usp=sharing)
* Reading: Chapters ~~2, 14, 15~~, 16, 21 (DISTRIBUTED SYSTEMS: Concepts and Design - George Coulouris)