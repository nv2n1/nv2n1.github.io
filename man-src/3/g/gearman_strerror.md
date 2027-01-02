---
title: "gearman_strerror(3)"
name: "gearman_strerror"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_strerror/"
description: "gearman_strerror – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_strerror – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_return_t</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_strerror(gearman_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_success(gearman_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_failed(gearman_return_t rc)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_continue(gearman_return_t rc)</b></dt> 

</dl><p>Compile and link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_return_t</b> is used as a return/error type for all calls using <b>gearman_client_st</b> and <b>gearman_worker_st</b>. <b>GEARMAN_SUCCESS</b> is returned upon success, otherwise an error is returned. <b>gearman_failed()</b> can be used to see if the return value is a failing value. You can print a text version of the error message with <b>gearman_strerror()</b>.</p>
<p><b>gearman_success()</b> return true if <b>GEARMAN_SUCCESS</b> or if <b>GEARMAN_NO_PENDING_TASKS</b> tests true.</p>
<p><b>gearman_failed()</b> return true if any value other then <b>GEARMAN_SUCCESS</b> was provided.</p>
<p><b>gearman_continue()</b> returns true if any error related to non-blocking IO occurred. This should be used for testing loops.</p> <h3>Possible values of <b>gearman_return_t</b>:</h3> <dl> 
<dt><b>type GEARMAN_SUCCESS</b></dt> 
<dd>Success</dd>
</dl><dl> 
<dt><b>type GEARMAN_NO_PENDING_TASKS</b></dt> 
<dd><b>gearman_client_run_tasks()</b> was called and it has completed all tasks assigned to the client.</dd>
</dl><dl> 
<dt><b>type GEARMAN_IO_WAIT</b></dt> 
<dd>Blocking IO was found. gearman_continue() can be used to test for this.</dd>
</dl><dl> 
<dt><b>type GEARMAN_ERRNO</b></dt> 
<dd>System error occurred. Use either <b>gearman_client_errno()</b> or <b>gearman_worker_errno()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_NO_ACTIVE_FDS</b></dt> 
<dd>No active connections were available. gearman_continue() can be used to test for this.</dd>
</dl><dl> 
<dt><b>type GEARMAN_GETADDRINFO</b></dt> 
<dd>Name resolution failed for a host.</dd>
</dl><dl> 
<dt><b>type GEARMAN_NO_SERVERS</b></dt> 
<dd>No servers have been provided for the client/worker.</dd>
</dl><dl> 
<dt><b>type GEARMAN_LOST_CONNECTION</b></dt> 
<dd>Connection was lost to the given server.</dd>
</dl><dl> 
<dt><b>type GEARMAN_MEMORY_ALLOCATION_FAILURE</b></dt> 
<dd>Memory allocation failed.</dd>
</dl><dl> 
<dt><b>type GEARMAN_SERVER_ERROR</b></dt> 
<dd>An error occurred on the server.</dd>
</dl><dl> 
<dt><b>type GEARMAN_NOT_CONNECTED</b></dt> 
<dd>Client/Worker is not currently connected to the server.</dd>
</dl><dl> 
<dt><b>type GEARMAN_COULD_NOT_CONNECT</b></dt> 
<dd>Server name was valid, but a connection could not be made.</dd>
</dl><dl> 
<dt><b>type GEARMAN_ECHO_DATA_CORRUPTION</b></dt> 
<dd>Either <b>gearman_client_echo()</b> or <b>gearman_worker_echo()</b> echo was unsuccessful because the data was returned from <b>gearmand</b> corrupted.</dd>
</dl><dl> 
<dt><b>type GEARMAN_UNKNOWN_STATE</b></dt> 
<dd>The gearman_return_t was never set.</dd>
</dl><dl> 
<dt><b>type GEARMAN_FLUSH_DATA</b></dt> 
<dd>Internal state, should never be seen by either client or worker.</dd>
</dl><dl> 
<dt><b>type GEARMAN_SEND_BUFFER_TOO_SMALL</b></dt> 
<dd>Send buffer was too small.</dd>
</dl><dl> 
<dt><b>type GEARMAN_TIMEOUT</b></dt> 
<dd>A timeout occurred when making a request to the server.</dd>
</dl><dl> 
<dt><b>type GEARMAN_ARGUMENT_TOO_LARGE</b></dt> 
<dd>Argument was too large for the current buffer.</dd>
</dl><dl> 
<dt><b>type GEARMAN_INVALID_ARGUMENT</b></dt> 
<dd>One of the arguments to the given API call was invalid. EINVAL will be set if <b>gearman_client_error()</b> or <b>gearman_worker_error()</b> were not settable. This can also be returned if <b>GEARMAN_CLIENT_UNBUFFERED_RESULT</b> was set, but the client is not handling the data correctly.</dd>
</dl><h3>CLIENT ONLY</h3> <dl> 
<dt><b>type GEARMAN_NEED_WORKLOAD_FN</b></dt> 
<dd>A client was asked for work, but no <b>gearman_workload_fn</b> callback was specified. See <b>gearman_client_set_workload_fn()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_WORK_FAIL</b></dt> 
<dd>A task has failed, and the worker has exited with an error or it called <b>gearman_job_send_fail()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_IN_PROGRESS</b></dt> 
<dd><b>gearman_client_job_status()</b> has been called for a <b>gearman_job_handle_t</b> and the Job is currently being run by a worker.</dd>
</dl><dl> 
<dt><b>type GEARMAN_JOB_EXISTS</b></dt> 
<dd><b>gearman_client_job_status()</b> has been called for a <b>gearman_job_handle_t</b> and the Job is currently known by a server, but is not being run by a worker.</dd>
</dl><h3>WORKER ONLY</h3> <dl> 
<dt><b>type GEARMAN_INVALID_FUNCTION_NAME</b></dt> 
<dd>A worker was sent a request for a job that it did not have a valid function for.</dd>
</dl><dl> 
<dt><b>type GEARMAN_INVALID_WORKER_FUNCTION</b></dt> 
<dd>No callback was provided by the worker for a given function.</dd>
</dl><dl> 
<dt><b>type GEARMAN_NO_REGISTERED_FUNCTION</b></dt> 
<dd>A request for removing a given function from a worker was invalid since that function did not exist.</dd>
</dl><dl> 
<dt><b>type GEARMAN_NO_REGISTERED_FUNCTIONS</b></dt> 
<dd>The worker has not registered any functions.</dd>
</dl><dl> 
<dt><b>type GEARMAN_NO_JOBS</b></dt> 
<dd>No jobs were found for the worker. This error code is only returned if the worker has just made a request for jobs.</dd>
</dl><h3>WORKER TO CLIENT</h3>
<p>Client which have registered a custom <b>gearman_actions_t</b> may use these value as return values to the calling client.</p> <dl> 
<dt><b>type GEARMAN_WORK_DATA</b></dt> 
<dd>Worker has sent a chunked piece of data to the client via <b>gearman_job_send_data()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_WORK_WARNING</b></dt> 
<dd>Worker has issued a warning to the client via <b>gearman_job_send_warning()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_WORK_STATUS</b></dt> 
<dd>Status has been updated by the worker via <b>gearman_job_send_status()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_WORK_EXCEPTION</b></dt> 
<dd>Worker has sent an exception the client via <b>gearman_job_send_exception()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_WORK_FAIL</b></dt> 
<dd>A task has failed, and the worker has exited with an error or it called <b>gearman_job_send_fail()</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_WORK_ERROR</b></dt> 
<dd>A task has had an error and will be retried.</dd>
</dl><dl> 
<dt><b>type GEARMAN_PAUSE</b></dt> 
<dd>Used only in custom application for client return based on <b>GEARMAN_WORK_DATA</b>, <b>GEARMAN_WORK_WARNING</b>, <b>GEARMAN_WORK_EXCEPTION</b>, <b>GEARMAN_WORK_FAIL</b>, or <b>GEARMAN_WORK_STATUS</b>. <b>gearman_continue()</b> can be used to check for this value.</dd>
</dl><h3>WORKER TO CLIENT</h3>
<p>Any function defined by <b>gearman_worker_define_function()</b> may, and can only, return the following <b>gearman_return_t</b> values.</p> <dl> 
<dt><b>type GEARMAN_SUCCESS</b></dt> 
<dd>The function successfully completed the job.</dd>
</dl><dl> 
<dt><b>type GEARMAN_FATAL</b></dt> 

</dl><dl> 
<dt><b>type GEARMAN_FAIL</b></dt> 
<dd>The function failed to complete the job. <b>GEARMAN_FATAL</b> is the deprecated name for <b>GEARMAN_FAIL</b></dd>
</dl><dl> 
<dt><b>type GEARMAN_ERROR</b></dt> 
<dd>A task has had an error and will be retried.</dd>
</dl><dl> 
<dt><b>type GEARMAN_SHUTDOWN</b></dt> 
<dd><b>GEARMAN_SHUTDOWN</b> is a special case. If it is returned the client will be sent <b>GEARMAN_SUCCESS</b>, but <b>gearman_worker_work()</b> will exit with <b>GEARMAN_SHUTDOWN</b>.</dd>
</dl><h3>TASK ONLY</h3> <dl> 
<dt><b>type GEARMAN_NOT_FLUSHING</b></dt> 
<dd><b>gearman_task_send_workload()</b> failed, it was not in the correct state.</dd>
</dl><dl> 
<dt><b>type GEARMAN_DATA_TOO_LARGE</b></dt> 
<dd><b>gearman_task_send_workload()</b> failed, the data was too large to be sent.</dd>
</dl><dl> 
<dt><b>type GEARMAN_UNKNOWN_OPTION</b></dt> 
<dd>Default state of task return value.</dd>
</dl><h3>PROTOCOL</h3>
<p>If any of these errors occurred the connection will be dropped/reset.</p> <dl> 
<dt><b>type GEARMAN_INVALID_MAGIC</b></dt> 

</dl><dl> 
<dt><b>type GEARMAN_INVALID_COMMAND</b></dt> 

</dl><dl> 
<dt><b>type GEARMAN_INVALID_PACKET</b></dt> 

</dl><dl> 
<dt><b>type GEARMAN_UNEXPECTED_PACKET</b></dt> 

</dl><dl> 
<dt><b>type GEARMAN_TOO_MANY_ARGS</b></dt> 

</dl><h3>DEPRECATED</h3> <dl> 
<dt><b>type GEARMAN_IGNORE_PACKET</b></dt> 

</dl><dl> 
<dt><b>type GEARMAN_MAX_RETURN</b></dt> 

</dl><h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_error()</b> or <b>gearman_worker_error()</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
