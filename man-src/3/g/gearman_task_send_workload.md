---
title: "gearman_task_send_workload(3)"
name: "gearman_task_send_workload"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_task_send_workload/"
description: "gearman_task_send_workload – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_task_send_workload – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_task_st</b></dt> 

</dl><dl> 
<dt><b>void gearman_task_free(gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>void *gearman_task_context(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>void gearman_task_set_context(gearman_task_st *task, void *context)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_task_function_name(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_task_unique(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_task_job_handle(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_task_is_known(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_task_is_running(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>uint32_t gearman_task_numerator(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>uint32_t gearman_task_denominator(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>void gearman_task_give_workload(gearman_task_st *task, const void *workload, size_t workload_size)</b></dt> 

</dl><dl> 
<dt><b>size_t gearman_task_send_workload(gearman_task_st *task, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>const void *gearman_task_data(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>size_t gearman_task_data_size(const gearman_task_st *task)</b></dt> 

</dl><dl> 
<dt><b>void *gearman_task_take_data(gearman_task_st *task, size_t *data_size)</b></dt> 

</dl><dl> 
<dt><b>size_t gearman_task_recv_data(gearman_task_st *task, void *data, size_t data_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_task_error(const gearman_task_st *task)</b></dt> 

</dl><p>Added in version 0.21.</p><dl> 
<dt><b>gearman_return_t gearman_task_return(const gearman_task_st *task)</b></dt> 

</dl><p>Added in version 0.21.</p><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p>A <b>gearman_task_st</b> represents a task. Work that is sent by a client to a gearman server is seen as a task (a worker receives a task in the form of a job.</p>
<p>Tasks, i.e. <b>gearman_task_st</b> are created by calling either <b>gearman_execute()</b>, <b>gearman_client_add_task()</b>, or <b>gearman_client_add_task_background()</b>.</p>
<p><b>gearman_client_add_task_status()</b> can also create <b>gearman_task_st</b>, these tasks will be used to monitor a previously created <b>gearman_task_st</b>.</p>
<p><b>gearman_task_free()</b> is used to free a task. This only needs to be done if a task was created with a preallocated structure or if you want to clean up the memory of a specific task.</p>
<p><b>gearman_task_set_context()</b> sets the given context of the <b>gearman_task_st</b>. The context can be used to pass information to a <b>gearman_task_st</b>.</p>
<p><b>gearman_task_context()</b> returns the context that was used in the creation of the <b>gearman_task_st</b> (or that was set with <b>gearman_task_set_context()</b>.</p>
<p><b>gearman_task_data()</b> returns the current data that has been returned to the task. <b>gearman_task_data_size()</b> will give you the size of the value. <b>gearman_task_take_data()</b> is the same as <b>gearman_task_data()</b> but the value that is returned must be freed by the client (<b><a href="/docs/linux/man/3-free/">free</a>(3)</b>). <b>gearman_task_recv_data()</b> can be used with pre-allocated buffers.</p>
<p><b>gearman_task_is_known()</b>, <b>gearman_task_is_running()</b>, <b>gearman_task_numerator()</b>, and <b>gearman_task_denominator()</b>, return values related to the last status update that was made to the <b>gearman_task_st</b>. They do not cause the <b>gearman_task_st</b> to update itself.</p>
<p><b>gearman_task_error()</b> return the last error message that the <b>gearman_task_st</b> encountered. <b>gearman_task_return()</b> return the last <b>gearman_return_t</b> stored. A value of <b>GEARMAN_UNKNOWN_STATE</b> means that the task has not been submitted to server yet, or that no function was available if the job has been submitted.</p> <h2>RETURN VALUE</h2>
<p>Various. Values that are returned by <b>gearman_task_take_data()</b> must have <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> called on them.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
