---
title: "gearman_client_set_task_context_free_fn(3)"
name: "gearman_client_set_task_context_free_fn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_set_task_context_free_fn/"
description: "gearman_client_set_task_context_free_fn – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_set_task_context_free_fn – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_client_st</b></dt> 

</dl><dl> 
<dt><b>type gearman_task_context_free_fn</b></dt> 

</dl><dl> 
<dt><b>int gearman_client_timeout(gearman_client_st *client)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_timeout(gearman_client_st *client, int timeout)</b></dt> 

</dl><dl> 
<dt><b>void *gearman_client_context(const gearman_client_st *client)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_context(gearman_client_st *client, void *context)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_workload_malloc_fn(gearman_client_st *client, gearman_malloc_fn *function, void *context)</b></dt> 

</dl><p>Deprecated since version 0.23: Use gearman_allocator_t</p><dl> 
<dt><b>void gearman_client_set_workload_free_fn(gearman_client_st *client, gearman_free_fn *function, void *context)</b></dt> 

</dl><p>Deprecated since version 0.23: Use gearman_allocator_t</p><dl> 
<dt><b>void gearman_client_task_free_all(gearman_client_st *client)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_task_context_free_fn(gearman_client_st *client, gearman_task_context_free_fn *function)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_st</b> is used for client communication with the server.</p>
<p><b>gearman_client_context()</b> and <b>gearman_client_set_context()</b> can be used to store an arbitrary object for the user.</p>
<p><b>gearman_client_set_task_context_free_fn()</b> sets a trigger that will be called when a <b>gearman_task_st</b> is released.</p>
<p><b>gearman_client_timeout()</b> and <b>gearman_client_set_timeout()</b> get and set the current connection timeout value, in milliseconds, for the client.</p>
<p>Normally <b><a href="/docs/linux/man/3-malloc/">malloc</a>(3)</b> and <b><a href="/docs/linux/man/3-free/">free</a>(3)</b> are used for allocation and releasing workloads. <b>gearman_client_set_workload_malloc_fn()</b> and <b>gearman_client_set_workload_free_fn()</b> can be used to replace these with custom functions. (These have been deprecated, please see <b>gearman_allocator_t</b> for the updated interface.</p>
<p><b>gearman_client_task_free_all()</b> is used to free all current <b>gearman_task_st</b> that have been created with the <b>gearman_client_st</b>.</p>
<p><b>Warning:</b></p> <p>By calling <b>gearman_client_task_free_all()</b> you can end up with a SEGFAULT if you try to use any <b>gearman_task_st</b> that you have kept pointers too.</p><h2>RETURN VALUE</h2>
<p><b>gearman_client_timeout()</b> returns an integer representing the amount of time in milliseconds to wait for a connection before throwing an error. A value of -1 means an infinite timeout value.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_create(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
