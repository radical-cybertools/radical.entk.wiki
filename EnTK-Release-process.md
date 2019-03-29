# EnTK Release Process

This document covers the steps to make a monthly release of 
EnTK. EnTK is released to the PyPi and Conda package repos.

At a high level, there are three steps associated with
each release:

1. Creating milestones
2. Branch management
3. Release

Let's take a look at each of the steps in detail.

## Creating milestones

Each release is associated with a milestone. As such, we have a new milestone
every month. It is recommended to use either the version number of the next
release or month+year to identify this milestone.

* Create a milestone by going to the Issues tab and clicking on the milestone
button under the tab. Give the milestone an appropriate name. A due date can
be added as well (1st Tuesday of a month).
* Go through the list of open issues, identify issues that can be fixed and
tested for the next release. Tag these issues with the current milestone.

### Priorities

Use the priority of the issues to guide which issues need to be part of 
the milestone. Priorities are usually assigned by the developers/managers
at the time of issue creation, but can be revisited when creating a
milestone.

### Version

Versioning is of the format ``major.minor.patch`` 

## Branch management

## Release