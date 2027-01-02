---
title: "gearman_worker_remove_options(3)"
name: "gearman_worker_remove_options"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_remove_options/"
description: "gearman_worker_remove_options – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_remove_options – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_worker_options_t</b></dt> 

</dl><dl> 
<dt><b>gearman_worker_options_t gearman_worker_options(const gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_add_options(gearman_worker_st *worker, gearman_worker_options_t options)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_remove_options(gearman_worker_st *worker, gearman_worker_options_t options)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_set_options(gearman_worker_st *worker, gearman_worker_options_t options)</b></dt> 

</dl><p>Deprecated since version 0.21.</p><h2>DESCRIPTION</h2>
<p><b>gearman_worker_options()</b> returns the <b>gearman_worker_options_t</b> for <b>gearman_worker_st</b>. You enable options via <b>gearman_worker_add_options()</b> and disable options via <b>gearman_worker_remove_options()</b>.</p>
<p>The currently supported options are:</p>
<p>Enable non-block IO for the worker.</p> <dl> 
<dt><b>type GEARMAN_WORKER_GRAB_UNIQ</b></dt> 

</dl><p>Only grab jobs that have been assigned unique values. This is useful for workers who only want to worker with background jobs.</p> <dl> 
<dt><b>type GEARMAN_WORKER_TIMEOUT_RETURN</b></dt> 

</dl><p>Has a return timeout been set for the worker.</p> <h2>RETURN VALUE</h2>
<p>Various</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
