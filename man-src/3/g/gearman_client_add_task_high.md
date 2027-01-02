---
title: "gearman_client_add_task_high(3)"
name: "gearman_client_add_task_high"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_add_task_high/"
description: "gearman_client_add_task_high – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_add_task_high – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_task_st *gearman_client_add_task(gearman_client_st *client, gearman_task_st *task, void *context, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>gearman_task_st *gearman_client_add_task_high(gearman_client_st *client, gearman_task_st *task, void *context, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><dl> 
<dt><b>gearman_task_st *gearman_client_add_task_low(gearman_client_st *client, gearman_task_st *task, void *context, const char *function_name, const char *unique, const void *workload, size_t workload_size, gearman_return_t *ret_ptr)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_add_task()</b> creates a task and adds it to the given <b>gearman_client_st</b>. Execution of the task does not begin until <b>gearman_client_run_tasks()</b> is called.</p>
<p>If the unique value is not set, then a unique will be assigned.</p>
<p><b>gearman_client_add_task_high()</b> and <b>gearman_client_add_task_low()</b> are identical to <b>gearman_client_do()</b>, only they set the priority to either high or low.</p> <h2>RETURN VALUE</h2>
<p>The <b>gearman_task_st</b> is created and a pointer to it is returned. On error NULL is returned and ret_ptr is set with a <b>gearman_return_t</b>.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
