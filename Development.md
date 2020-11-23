# Features

## Full Async WF execution

### Description
    1. tasks and task dependencies can be added during execution
    2. control is returned to the application during execution
    3. multiple (independent) workflows can be executed concurrently

### Requirements


## Handle failures programmatically

### Description
There is request for EnTK to handle different types of workflow failures programmatically. Currently, EnTK only handles tasks failure as a global behavior. Based on a boolean value, EnTK will either resubmit for execution any task that failed or none. Breaking the global behavior and introducing a more fine grained failure handling is desired.

