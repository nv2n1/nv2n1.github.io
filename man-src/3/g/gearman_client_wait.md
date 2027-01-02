---
title: "gearman_client_wait(3)"
name: "gearman_client_wait"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_wait/"
description: "gearman_client_wait – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_wait – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_client_wait(gearman_client_st *client)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p>Calling <b>gearman_client_wait()</b> causes the calling code to sleep until either the timeout in <b>gearman_client_st</b> is reached or <b>gearmand</b> responds to the client.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_return_t</b></p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
