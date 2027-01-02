---
title: "gearman_client_echo(3)"
name: "gearman_client_echo"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_echo/"
description: "gearman_client_echo – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_echo – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_client_echo(gearman_client_st *client, const void *workload, size_t workload_size)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_echo(gearman_worker_st *worker, const void *workload, size_t workload_size)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gearman_client_echo()</b> and <b>gearman_worker_echo()</b> send a message to a <b>gearmand</b> server. The server will then respond with the message that it sent. These commands are just for testing the connection to the servers that were configure for the <b>gearman_client_st</b> and the <b>gearman_worker_st</b> that were used.</p> <h2>RETURN VALUE</h2>
<p><b>gearman_return_t</b></p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
