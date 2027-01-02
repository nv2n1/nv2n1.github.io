---
title: "gearman_worker_error(3)"
name: "gearman_worker_error"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_error/"
description: "gearman_worker_error – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_error – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>const char *gearman_worker_error(const gearman_worker_st *worker)</b></dt> 

</dl><dl> 
<dt><b>int gearman_worker_errno(gearman_worker_st *worker)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_worker_error()</b> and <b>gearman_worker_errno()</b> report on the last errors that the worker reported/stored in <b>gearman_worker_st</b>. If you are interested in recording all errors please see <b>gearman_worker_set_log_fn()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_worker_errno()</b> returns the last <b>errno</b> that the worker recorded.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
