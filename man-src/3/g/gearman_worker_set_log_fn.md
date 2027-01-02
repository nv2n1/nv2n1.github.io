---
title: "gearman_worker_set_log_fn(3)"
name: "gearman_worker_set_log_fn"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_set_log_fn/"
description: "gearman_worker_set_log_fn – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_set_log_fn – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>void gearman_worker_set_log_fn(gearman_worker_st *worker, gearman_log_fn *function, void *context, gearman_verbose_t verbose)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gearman_worker_set_log_fn()</b> is similar to <b>gearman_client_set_log_fn()</b> but it used with workers, aka, <b>gearman_worker_st</b>. <b>gearman_worker_set_log_fn()</b> allows you to register a callback that will be passed all error messages that are givin to the worker.</p>
<p>See <b>gearman_log_fn</b> for a description of the callback.</p>
<p>See <b>gearman_verbose_t</b> for more information on logging levels.</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_set_log_fn(3)</b> <b>gearman_log_fn</b> <b>gearman_verbose_t</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
