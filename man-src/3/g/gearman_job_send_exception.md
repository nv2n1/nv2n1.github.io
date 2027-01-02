---
title: "gearman_job_send_exception(3)"
name: "gearman_job_send_exception"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_job_send_exception/"
description: "gearman_job_send_exception – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_job_send_exception – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_job_st</b></dt> 

</dl><dl> 
<dt><b>void gearman_job_free(gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_job_send_data(gearman_job_st *job, const void *data, size_t data_size)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_job_send_warning(gearman_job_st *job, const void *warning, size_t warning_size)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_job_send_status(gearman_job_st *job, uint32_t numerator, uint32_t denominator)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_job_send_complete(gearman_job_st *job, const void *result, size_t result_size)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_job_send_exception(gearman_job_st *job, const void *exception, size_t exception_size)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_job_send_fail(gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_job_handle(const gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_job_function_name(const gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_job_unique(const gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>const void *gearman_job_workload(const gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>size_t gearman_job_workload_size(const gearman_job_st *job)</b></dt> 

</dl><dl> 
<dt><b>void *gearman_job_take_workload(gearman_job_st *job, size_t *data_size)</b></dt> 

</dl><dl> 
<dt><b>gearman_client_st *gearman_job_use_client(gearman_job_st *job)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_job_st</b> are passed to worker functions to represent jobs that are being run by <b>gearman_worker_work()</b>.</p>
<p><b>gearman_job_free()</b> is used to free a job. This only needs to be done if a task was created with a preallocated structure.</p>
<p><b>gearman_job_handle()</b> returns the job handle(see <b>gearman_job_handle_t</b> for more information).</p>
<p><b>gearman_job_function_name()</b> return the name of the function that the job was set to execute against.</p>
<p><b>gearman_job_unique()</b> return the unique value that was used for <b>gearman_job_st</b>.</p>
<p>gearman_job_take_workload returns the <b>gearman_job_st</b> workload. The size of it can be determined with <b>gearman_job_workload_size()</b>. <b>gearman_job_take_workload()</b> is the same as <b>gearman_job_workload()</b> with the exception that the result must be <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> by the caller.</p>
<p>gearman_job_use_client returns a <b>gearman_client_st</b> configured from gearman_job_st. The gearman_client_st can be used to communicate client API commands to the server. You do not, and should not, call <b>gearman_client_free()</b> on the gearman_client_st. It is cleaned up when job is cleaned up.</p> <h2>RETURN VALUE</h2>
<p>A value of <b>gearman_return_t</b> is returned. On success that value will be :c:type::<i>GEARMAN_SUCCESS</i>. Use <b>gearman_strerror()</b> to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
