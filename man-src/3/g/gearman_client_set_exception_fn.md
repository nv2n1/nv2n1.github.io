---
title: "gearman_client_set_exception_fn(3)"
name: "gearman_client_set_exception_fn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_set_exception_fn/"
description: "gearman_client_set_exception_fn – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_set_exception_fn – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_actions_t</b></dt> 

</dl><dl> 
<dt><b>type gearman_workload_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_created_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_data_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_warning_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_universal_status_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_exception_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_fail_fn</b></dt> 

</dl><dl> 
<dt><b>type gearman_complete_fn</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_workload_fn(gearman_client_st *client, gearman_workload_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_created_fn(gearman_client_st *client, gearman_created_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_data_fn(gearman_client_st *client, gearman_data_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_warning_fn(gearman_client_st *client, gearman_warning_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_status_fn(gearman_client_st *client, gearman_universal_status_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_complete_fn(gearman_client_st *client, gearman_complete_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_exception_fn(gearman_client_st *client, gearman_exception_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_set_fail_fn(gearman_client_st *client, gearman_fail_fn *function)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_clear_fn(gearman_client_st *client)</b></dt> 

</dl><dl> 
<dt><b>const char *gearman_client_do_job_handle(gearman_client_st *client)</b></dt> 

</dl><p>Link to -lgearman</p><h2>DESCRIPTION</h2>
<p>Callbacks for client execution task states.</p>
<p><b>gearman_client_set_data_fn()</b> sets the callback function that will be called if server is to make a request to the client to provide more data.</p>
<p><b>gearman_client_do_job_handle()</b> gest the job handle for the running task. This should be used between repeated <b>gearman_client_do()</b> (and related) calls to get information.</p>
<p><b>gearman_client_clear_fn()</b> can be called to remove all existing <b>gearman_actions_t</b> that have been set.</p>
<p><b>gearman_client_set_created_fn()</b>, <b>gearman_client_set_data_fn()</b>, <b>gearman_client_set_warning_fn()</b>, <b>gearman_client_set_status_fn()</b>, <b>gearman_client_set_complete_fn()</b>, <b>gearman_client_set_exception_fn()</b>, and <b>gearman_client_set_fail_fn()</b>, set callback functions for the different states of execution for a client request. Each request, ie a creation of <b>gearman_task_st</b>, keeps a copy of callbacks when it is created.</p>
<p><b>gearman_client_set_exception_fn()</b> will only be called if exceptions are enabled on the server. You can do this by calling <b>gearman_client_set_server_option()</b>.</p>
<p>An example of this:</p> 
<pre>const char *EXCEPTIONS=&quot;exceptions&quot;;
gearman_client_set_server_option(client, EXCEPTIONS, strlen(EXCEPTIONS));
</pre>
<h2>RETURN VALUE</h2>
<p>None</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_error(3)</b> or <b>gearman_worker_error(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
