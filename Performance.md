# Replica Exchange

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/repex/trestles-128-256-many-cycles.png)
Generated via [trestles-128-256-many-cycles.py](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/repex/trestles-128-256-many-cycles.py)

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/repex/trestles-enmd-vs-repex.png)
Generated via [trestles-enmd-vs-repex.py](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/repex/trestles-enmd-vs-repex.py)

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/repex/trestles-variable-pilots-variable-replicas.png)
Generated via [trestles-variable-pilots-variable-replicas.py](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/repex/trestles-variable-pilots-variable-replicas.py)

# Simulation-Analysis

![](https://github.com/radical-cybertools/ExTASY/blob/devel/plots/March/enmd_grlsd_stampede_cores_vsnumberofconfigs_tsteps-300k/figure.png)

```
X-axis: x/y where x is the pilot size, y is the number of compute units
In this experiment, each compute unit performs one simulation. Hence, y is also the number of simulations.
Y-axis: Execution time (seconds)

Blue bars: simulation phase
Green bars: analysis phase

Each simulation done with 2 cores each. Analysis phase performed over all cores(=N).
```

![](https://github.com/radical-cybertools/ExTASY/blob/devel/plots/March/enmd_coam_stampede_vilin_tsteps-50000/figure.png)

```
X-axis: x/y/z where x is the pilot size, y is the number of compute units, z is the number of ensemble members 
In this experiment, the 'z' ensemble members are divided over the 'y' compute units for simulation.
y1-axis: Execution time for individual phases(seconds)
y2-axis: Total execution time for both phases

Blue bars: simulation phase
Green bars: analysis phase

Each simulation done with 1 core each. Analysis phase performed over all cores(=N).
```

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/simanalysis/sim_ana_zero_workload_results_local.png)

The above graph shows the simulation-analysis pattern executing 1 .. 64 'idle' (0 sec simulation + 0 sec analysis) workloads  on 1, 2, 4 and 8 cores.

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/simanalysis/sim_ana_10sec_workload_results_local.png)

The above graph shows the simulation-analysis pattern executing 1 .. 64 '10 second' (10 sec simulation + 10 sec analysis) workloads  on 1, 2, 4 and 8 cores.

# AllPairs

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/allpairs/run_2015-05-19.png)

Generated via [run_2015-05-19.py](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/allpairs/run_2015-05-19.py)

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/allpairs/run_042215.png)

Generated via [run_042215.py](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/allpairs/run_042215.py)

![](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/allpairs/run2.png)

Generated via [run2.py](https://github.com/radical-cybertools/radical.ensemblemd/blob/devel/performance/allpairs/run2.py)
