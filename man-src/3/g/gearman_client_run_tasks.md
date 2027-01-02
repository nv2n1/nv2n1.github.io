---
title: "gearman_client_run_tasks(3)"
name: "gearman_client_run_tasks"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_run_tasks/"
description: "gearman_client_run_tasks – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_run_tasks – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_client_run_tasks(gearman_client_st *client)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_run_tasks()</b> executes one or more tasks that have been added via <b>gearman_client_add_task()</b>, <b>gearman_client_add_task_status()</b> or <b>gearman_client_add_task_background()</b>.</p>
<p><b>gearman_client_run_tasks()</b> can also be used with <b>gearman_execute()</b> if either non-blocking or background tasks were created with it.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_return_t</b></p>
<p>If <b>GEARMAN_PAUSE</b> is returned one of the tasks has &quot;paused&quot; in order to give the caller an opportunity to take some actions (like read data, handle an exception, etc...). See <b>gearman_task_st</b> for more information about the state of a task.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
