## Introduction

The aim of the all-hands testing is to assert that (a) EnsembleMD is working correctly within the confines of the currently existing examples, and (b) framework overhead and workload execution performance lies within reasonable means. A secondary but not less important goal is to assert  that the documentation has reached a level of maturity at which it can be used and understood by people who are not directly contributing to the project. The test procedure below lays out a set of steps to test the assertions above.

## Testing Procedure

* Test results and general comments are exclusively recorded in GoogleDocs: https://docs.google.com/spreadsheets/d/1N9UUo_t5rbrgyo7mGDtQg1pFajUS2_62zAUsACEqP-Y/
* Errors and bugs are exclusively reported in GitHub: https://github.com/radical-cybertools/radical.ensemblemd
* Questions are exclusively asked via the mailing-list: https://groups.google.com/forum/#!forum/ensemblemd-users
* Log files and profiling outputs are exclusively stored as GitHub Gists (gist.github.com). Links to Gists are added to the Google Doc. 

### Preparation 

Open the spreadsheet in Google Docs (https://docs.google.com/spreadsheets/d/1N9UUo_t5rbrgyo7mGDtQg1pFajUS2_62zAUsACEqP-Y), right-click on the tab called "TEMPLATE" at the bottom and select "Duplicate". Rename the tab to your name.  

### 1. Installation 

Point browser to http://radicalensemblemd.readthedocs.org/en/latest and follow the instructions in section two to install EnsembleMD on your 'local' machine, laptop, VM, etc. Report whether you were successful and if yes, report the version number that you see at the end of step 2.1. If you encounter problems, report them at https://github.com/radical-cybertools/radical.ensemblemd.

**Use this installation / virtualenv for all other steps and tasks!** 

### 2. Orientation

(Please read the whole paragraph before you start)

Point your browser to http://radicalensemblemd.readthedocs.org/en/latest and try to figure out how to run an ensemble (or "bag") of `misc.chksum` kernels with 128 members (or "tasks") on 1 core on your local machine. Each task should use an input file of size 10 kBytes [1] (all input files can be identical). The resulting 128 checksums should be download to the 'local' machine.

Once you have succeeded with that, run the same ensemble on 128 cores on stampede.

Before you start the two runs, figure out how you can generate an execution profile and enable it for both runs. Report whether you were successful and if yes, report the runtime of the two ensembles, upload the two profiling log as a Gists (https://gist.github.com/) and report the two links. If you encounter problems, report them at https://github.com/radical-cybertools/radical.ensemblemd and add the link(s) to the ticket.

[1] You can create a 10 kB file with the following command: ``dd if=/dev/zero of=input.dat bs=10000 count=1``

### 3. Scale-Up Profiling

(Please read the whole paragraph before you start)

Use the same example from above and run it with 128, 256, 512 and 1024 ensembles on 128 cores on stampede, again with profiling enabled. Upload the four resulting profiling log as a Gists (https://gist.github.com/) and report the two links in the spread sheet.  If you encounter problems, report them at https://github.com/radical-cybertools/radical.ensemblemd and add the link(s) to the ticket.

### PATERN-SPECIFIC TESTING BELOW 

### Simulation-Analysis (Giannis, Mark)

### Replica Exchange (Vivek, Matteo)

### AllPairs (Antons, Andre)


* General documentation review
  * 

* Pipeline Pattern [?]
  * Documentation
  * Example(s) run locally and on Stampede

* Simulation-Analysis-Patterns [?]
  * Documentation
  * Example(s) run locally and on Stampede

* RepEx-Patterns [?]
  * Documentation
  * Example(s) run locally and on Stampede

* All-Pairs-Patterns [?]
  * Documentation
  * Example(s) run locally and on Stampede