---
title: "gearman_job_handle_t(3)"
name: "gearman_job_handle_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_job_handle_t/"
description: "gearman_job_handle_t – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_job_handle_t – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_job_handle_t</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p>A <b>gearman_job_handle_t</b> represents a &quot;job handle&quot;. A job handle is a text string that represents the name of a task (in truth gearman_job_handle_t is a typedef'ed char[<b>GEARMAN_JOB_HANDLE_SIZE</b>]).</p>
<p><b>gearman_client_job_status()</b> use handles to find the status of tasks. When passed to <b>gearman_client_do_background()</b> it will be populated with the job handle.</p> <h2>RETURN VALUE</h2>
<p>None.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_job_st</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
