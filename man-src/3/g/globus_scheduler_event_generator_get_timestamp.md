---
title: "globus_scheduler_event_generator_get_timestamp(3)"
name: "globus_scheduler_event_generator_get_timestamp"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_scheduler_event_generator_get_timestamp/"
description: "globus_scheduler_event_generator_api – Scheduler Implementation API"
---

<p>globus_scheduler_event_generator_api – Scheduler Implementation API</p>
<p> <br/> - Scheduler Implementation API.</p>
 <h2>SYNOPSIS</h2>
<h3>Enumerations</h3><p>enum globus_scheduler_event_generator_error_t { GLOBUS_SEG_ERROR_TYPE_NULL = 1024, GLOBUS_SEG_ERROR_TYPE_ALREADY_SET, GLOBUS_SEG_ERROR_TYPE_INVALID_MODULE, GLOBUS_SEG_ERROR_TYPE_INVALID_FORMAT, GLOBUS_SEG_ERROR_TYPE_OUT_OF_MEMORY, GLOBUS_SEG_ERROR_TYPE_LOADING_MODULE }</p><h3>Functions</h3><pre><code>globus_result_t globus_scheduler_event (const char *format,...)
globus_result_t globus_scheduler_event_pending (time_t timestamp, const char *jobid)
globus_result_t globus_scheduler_event_active (time_t timestamp, const char *jobid)
globus_result_t globus_scheduler_event_failed (time_t timestamp, const char *jobid, int failure_code)
globus_result_t globus_scheduler_event_done (time_t timestamp, const char *jobid, int exit_code)
globus_result_t globus_scheduler_event_generator_get_timestamp (time_t *timestamp)</code></pre><h2>Detailed Description</h2>
<p>Scheduler Implementation API.</p>
<p>Scheduler-specific SEG module implementations use this API to issue events to the Job State Monitor. Events occur whenever a job is placed in the scheduler's queue (PENDING), begins execution (ACTIVE), terminates successfully (DONE), or ends abnormally (FAILED).</p>

<p>A SEG module should register an event with the Globus event driver (most likely using either the Globus Callback or Globus XIO interfaces) in its activation function and then return. All events should be triggered from callbacks. When the SEG detects that it should terminate, it will deactivate the SEG module it started. The SEG module should wait for any outstanding callbacks to subside and before returning from its deactivation function to ensure that all events will be properly dispatched. After deactivation is complete, the SEG will unload the shared module and terminate.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>globus_scheduler_event_generator_error_t</b></h3>
<p>Error types used by the SEG.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>GLOBUS_SEG_ERROR_TYPE_NULL </i></b></dt> 
<dd>NULL Parameter</dd> 
<dt><b><i>GLOBUS_SEG_ERROR_TYPE_ALREADY_SET </i></b></dt> 
<dd>Already called a one-time function</dd> 
<dt><b><i>GLOBUS_SEG_ERROR_TYPE_INVALID_MODULE </i></b></dt> 
<dd>Shared module missing descriptor</dd> 
<dt><b><i>GLOBUS_SEG_ERROR_TYPE_INVALID_FORMAT </i></b></dt> 
<dd>Invalid printf format for SEG protocol message</dd> 
<dt><b><i>GLOBUS_SEG_ERROR_TYPE_OUT_OF_MEMORY </i></b></dt> 
<dd>Out of memory</dd> 
<dt><b><i>GLOBUS_SEG_ERROR_TYPE_LOADING_MODULE </i></b></dt> 
<dd>Unable to load scheduler module</dd>
</dl> <h2>Function Documentation</h2> <h3>globus_result_t globus_scheduler_event (const char * format, ...)</h3>
<p>Send an arbitrary SEG notification.</p>

<p><b>Parameters</b></p>
<p><i>format</i> Printf-style format of the SEG notification message
<br/>
<i>...</i> Varargs which will be interpreted as per format.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Scheduler message sent or queued.
<br/>
<i>GLOBUS_SEG_ERROR_NULL</i> Null format.
<br/>
<i>GLOBUS_SEG_ERROR_INVALID_FORMAT</i> Unable to determine length of formatted string.</p> <h3>globus_result_t globus_scheduler_event_active (time_t timestamp, const char * jobid)</h3>
<p>Send a job active event to the JobSchedulerMonitor implementation.</p>

<p><b>Parameters</b></p>
<p><i>timestamp</i> Timestamp to use for the event. If set to 0, the time which this function was called is used.
<br/>
<i>jobid</i> String indicating the scheduler-specific name of the job.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Scheduler message sent or queued.
<br/>
<i>GLOBUS_SEG_ERROR_NULL</i> Null jobid.
<br/>
<i>GLOBUS_SEG_ERROR_INVALID_FORMAT</i> Unable to determine length of formatted string.</p> <h3>globus_result_t globus_scheduler_event_done (time_t timestamp, const char * jobid, int exit_code)</h3>
<p>Send a job done event to the JobSchedulerMonitor implementation.</p>

<p><b>Parameters</b></p>
<p><i>timestamp</i> Timestamp to use for the event. If set to 0, the time which this function was called is used.
<br/>
<i>jobid</i> String indicating the scheduler-specific name of the job.
<br/>
<i>exit_code</i> Exit code of the process if known.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Scheduler message sent or queued.
<br/>
<i>GLOBUS_SEG_ERROR_NULL</i> Null jobid.
<br/>
<i>GLOBUS_SEG_ERROR_INVALID_FORMAT</i> Unable to determine length of formatted string.</p> <h3>globus_result_t globus_scheduler_event_failed (time_t timestamp, const char * jobid, int failure_code)</h3>
<p>Send a job failed event to the JobSchedulerMonitor implementation.</p>

<p><b>Parameters</b></p>
<p><i>timestamp</i> Timestamp to use for the event. If set to 0, the time which this function was called is used.
<br/>
<i>jobid</i> String indicating the scheduler-specific name of the job.
<br/>
<i>failure_code</i> Failure code of the process if known.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Scheduler message sent or queued.
<br/>
<i>GLOBUS_SEG_ERROR_NULL</i> Null jobid.
<br/>
<i>GLOBUS_SEG_ERROR_INVALID_FORMAT</i> Unable to determine length of formatted string.</p> <h3>globus_result_t globus_scheduler_event_generator_get_timestamp (time_t * timestamp)</h3>
<p>Get the timestamp for the earliest event an SEG module should send.</p>

<p><b>Parameters</b></p>
<p><i>timestamp</i> Pointer to a time_t which will be set to the timestamp passed to the SEG executable. The module should not send any events which occur prior to this timestamp.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SEG_ERROR_NULL</i> Null timestamp.
<br/>
<i>GLOBUS_SUCCESS</i> Timestamp value updated. If the timestamp was not set on the SEG command-line, then the value pointed to by <i>timestamp</i> will be set to 0.</p> <h3>globus_result_t globus_scheduler_event_pending (time_t timestamp, const char * jobid)</h3>
<p>Send a job pending event to the JobSchedulerMonitor implementation.</p>

<p><b>Parameters</b></p>
<p><i>timestamp</i> Timestamp to use for the event. If set to 0, the time which this function was called is used.
<br/>
<i>jobid</i> String indicating the scheduler-specific name of the job.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Scheduler message sent or queued.
<br/>
<i>GLOBUS_SEG_ERROR_NULL</i> Null jobid.
<br/>
<i>GLOBUS_SEG_ERROR_INVALID_FORMAT</i> Unable to determine length of formatted string.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_scheduler_event_generator from the source code.</p>
