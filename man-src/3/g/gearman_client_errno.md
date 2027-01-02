---
title: "gearman_client_errno(3)"
name: "gearman_client_errno"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_errno/"
description: "gearman_client_errno – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_errno – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>const char *gearman_client_error(const gearman_client_st *client)</b></dt> 

</dl><dl> 
<dt><b>int gearman_client_errno(gearman_client_st *client)</b></dt> 

</dl><p>Ling with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_client_error()</b> and <b>gearman_client_errno()</b> report on the last errors that the client reported/stored in <b>gearman_client_st</b>. If you are interested in recording all errors please see <b>gearman_client_set_log_fn()</b>.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_client_errno()</b> returns the last <b>errno</b> that the client recorded.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
