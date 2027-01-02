---
title: "gearman_task_attr_init_background(3)"
name: "gearman_task_attr_init_background"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_task_attr_init_background/"
description: "gearman_task_attr_init_background – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_task_attr_init_background – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_work_t</b></dt> 

</dl><dl> 
<dt><b>type gearman_job_priority_t</b></dt> 

</dl><dl> 
<dt><b>gearman_work_t gearman_work(gearman_job_priority_t priority)</b></dt> 

</dl><dl> 
<dt><b>gearman_work_t gearman_work_epoch(time_t epoch, gearman_job_priority_t priority)</b></dt> 

</dl><dl> 
<dt><b>gearman_work_t gearman_work_background(gearman_job_priority_t priority)</b></dt> 

</dl><p>Compile and link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_work_t</b> describe work for <b>gearman_execute()</b>.</p>
<p><b>gearman_work()</b> creates a <b>gearman_work_t</b> with a priority.</p>
<p><b>gearman_work_epoch()</b> creates a <b>gearman_work_t</b> which tells <b>gearman_execute()</b> to execute the workload at the time specified by epoch.</p>
<p><b>gearman_work_background()</b> creates a <b>gearman_work_t</b> which tells <b>gearman_execute()</b> to execute the workload as a background job.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_execute()</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
