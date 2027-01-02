---
title: "gearman_client_add_task_high_background(3)"
name: "gearman_client_add_task_high_background"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_add_task_high_background/"
description: "gearman_client_add_task_high_background – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_add_task_high_background – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_task_st *gearman_client_add_task_background(gearman_client_st *client, gearman_task_st *task, void *context, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>gearman_task_st *gearman_client_add_task_high_background(gearman_client_st *client, gearman_task_st *task, void *context, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>gearman_task_st *gearman_client_add_task_low_background(gearman_client_st *client, gearman_task_st *task, void *context, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_add_task_background()</b> creates a background task and adds it ito the given <b>gearman_client_st</b>. Execution of the task does not begin until <b>gearman_client_run_tasks()</b> is called.</p>
<p>If the unique value is not set, then a unique will be assigned.</p>
<p><b>gearman_client_add_task_high_background()</b> and <b>gearman_client_add_task_low_background()</b> are identical to <b>gearman_client_do()</b>, only they set the priority to either high or low.</p>
<p><b>Warning:</b></p> <p>You may wish to avoid using <b>gearman_client_add_task_background()</b> with a stack based allocated <b>gearman_task_st</b>. The most common issues related to ABI safety involve stack allocated structures. If you use a stack based <b>gearman_task_st</b> you must free it with <b>gearman_task_free()</b>.</p><h2>RETURN VALUE</h2>
<p>The <b>gearman_task_st</b> is created and a pointer to it is returned. On error NULL is returned and ret_ptr is set with a <b>gearman_return_t</b>.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_task_st</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
