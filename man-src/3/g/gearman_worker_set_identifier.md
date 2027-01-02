---
title: "gearman_worker_set_identifier(3)"
name: "gearman_worker_set_identifier"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_set_identifier/"
description: "gearman_worker_set_identifier – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_set_identifier – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_worker_set_identifier(gearman_worker_st *worker, const char *id, size_t id_size)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_worker_set_identifier()</b> sets the identifier that the server uses to identify the worker.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_worker_set_identifier()</b> return <b>gearman_return_t</b>.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b>gearmand</b> Gearman Client/Worker Library <b>gearman_worker_st</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
