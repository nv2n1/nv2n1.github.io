---
title: "gearman_worker_define_function(3)"
name: "gearman_worker_define_function"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_define_function/"
description: "gearman_worker_define_function – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_define_function – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_function_t</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_define_function(gearman_worker_st *worker, const char *function_name, const size_t function_name_length, const gearman_function_t function, const uint32_t timeout, void *context)</b></dt> 

</dl><dl> 
<dt><b>type gearman_function_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_aggregator_fn</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_worker_define_function()</b> defines functions for a worker.</p>
<p>The interface is callback by design. When the server has a job for the worker, <b>gearman_function_fn</b> is evoked with a <b>gearman_job_st</b> representing the job, and the context that was defined originally when the function was defined.</p>
<p>Results are sent back to the client by invoking <b>gearman_job_send_data()</b>.</p>
<p>If the client specified an reducer function, then the output of the <b>gearman_function_fn</b> will be sent to that function. You can split the work out to the reducer function by sending data multiple times with <b>gearman_job_send_data()</b>.</p>
<p>If any errors are detected then the entire job is cancelled. The <b>gearman_aggregator_fn</b> will be called when all mapped jobs have completed. The result of this function will be what is returned to the client.</p>
<p>The callback function needs to return one of the following errors:</p>
<p><b>GEARMAN_SUCCESS</b></p>
<p>The function was successful.</p>
<p><b>GEARMAN_FAIL</b></p>
<p>An error has occurred, the job we not processed, and the worker cannot continue.</p>
<p><b>GEARMAN_ERROR</b></p>
<p>A transient error has occurred, like a network failure, and the job can be restarted.</p>
<p>If a value other then the above are returned it is converted to a <b>GEARMAN_FAIL</b> and <b>gearman_worker_work()</b> returns <b>GEARMAN_INVALID_ARGUMENT</b>.</p>
<p><b>gearman_job_send_complete()</b> and <b>gearman_job_send_fail()</b> cannot be used with any functions created with <b>gearman_worker_define_function()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_return_t</b></p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_strerror(3)</b> <b>gearman_client_error</b> <b>gearman_client_execute_reduce</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
