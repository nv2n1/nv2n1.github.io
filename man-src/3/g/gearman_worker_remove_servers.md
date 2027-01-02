---
title: "gearman_worker_remove_servers(3)"
name: "gearman_worker_remove_servers"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_worker_remove_servers/"
description: "gearman_worker_remove_servers – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_worker_remove_servers – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_worker_add_server(gearman_worker_st *worker, const char *host, in_port_t port)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_worker_add_servers(gearman_worker_st *worker, const char *servers)</b></dt> 

</dl><dl> 
<dt><b>void gearman_worker_remove_servers(gearman_worker_st *worker)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_worker_add_server()</b> will add an additional <b>gearmand</b> server to the list of servers that the worker will take work from.</p>
<p><b>gearman_worker_remove_servers()</b> will remove all servers from the <b>gearman_worker_st</b>.</p>
<p><b>gearman_worker_add_servers()</b> takes a list of <b>gearmand</b> servers that will be parsed to provide servers for the worker. The format for this is SERVER[:PORT][,SERVER[:PORT]]...</p>
<p>Examples of this are:</p> 
<pre>10.0.0.1,10.0.0.2,10.0.0.3
localhost234,jobserver2.domain.com:7003,10.0.0.3
</pre>
<h2>RETURN VALUE</h2>
<p><b>gearman_worker_add_server()</b> and <b>gearman_worker_remove_servers()</b> return <b>gearman_return_t</b>.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b>gearmand</b> Gearman Client/Worker Library <b>gearman_worker_st</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
