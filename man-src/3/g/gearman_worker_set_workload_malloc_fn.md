---
title: "gearman_worker_set_workload_malloc_fn(3)"
name: "gearman_worker_set_workload_malloc_fn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_set_workload_malloc_fn/"
description: "gearman_worker_set_workload_malloc_fn – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_set_workload_malloc_fn – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_worker_st</b></dt> 

</dl><dl> 
<dt><b>type gearman_worker_set_task_context_free_fn</b></dt> 

</dl><dl> 
<dt><b>int gearman_worker_timeout(gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_set_timeout(gearman_worker_st *worker, int timeout)</b></dt> 

</dl><dl> 
<dt><b>void *gearman_worker_context(const gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_set_context(gearman_worker_st *worker, void *context)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_set_workload_malloc_fn(gearman_worker_st *worker, gearman_malloc_fn *function, void *context)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_set_workload_free_fn(gearman_worker_st *worker, gearman_free_fn *function, void *context)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_wait(gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_register(gearman_worker_st *worker, const char *function_name, uint32_t timeout)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_unregister(gearman_worker_st *worker, const char *function_name)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_unregister_all(gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>void gearman_job_free_all(gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>bool gearman_worker_function_exist(gearman_worker_st *worker, const char *function_name, size_t function_length)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_work(gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>gearman_job_st *gearman_worker_grab_job(gearman_worker_st *worker, gearman_job_st *job, gearman_return_t *ret_ptr)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_worker_st</b> is used for worker communication with the server.</p>
<p><b>gearman_worker_context()</b> and <b>gearman_worker_set_context()</b> can be used to store an arbitrary object for the user.</p>
<p><b>gearman_worker_set_task_context_free_fn()</b> sets a trigger that will be called when a <b>gearman_task_st</b> is released.</p>
<p><b>gearman_worker_timeout()</b> and <b>gearman_worker_set_timeout()</b> get and set the current timeout value, in milliseconds, for the worker.</p>
<p><b>gearman_worker_function_exist()</b> is used to determine if a given worker has a specific function.</p>
<p><b>gearman_worker_work()</b> have the worker execute against jobs until an error occurs.</p>
<p><b>gearman_worker_grab_job()</b> Takes a job from one of the job servers. It is the responsibility of the caller to free the job once they are done. This interface is used in testing, and is very rarely the correct interface to program against.</p>
<p>Normally <b><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</b> and <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> are used for allocation and releasing workloads. <b>gearman_worker_set_workload_malloc_fn()</b> and <b>gearman_worker_set_workload_free_fn()</b> can be used to replace these with custom functions.</p>
<p>If you need to remove a function from the server you can call either <b>gearman_worker_unregister_all()</b> to remove all functions that the worker has told the <b>gearmand</b> server about, or you can use <b>gearman_worker_unregister()</b> to remove just a single function.</p> <h2>RETURN</h2>
<p>Various</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
