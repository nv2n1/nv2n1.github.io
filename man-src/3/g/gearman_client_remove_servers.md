---
title: "gearman_client_remove_servers(3)"
name: "gearman_client_remove_servers"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_client_remove_servers/"
description: "gearman_client_remove_servers – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_client_remove_servers – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>gearman_return_t gearman_client_add_server(gearman_client_st *client, const char *host, in_port_t port)</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_client_add_servers(gearman_client_st *client, const char *servers)</b></dt> 

</dl><dl> 
<dt><b>void gearman_client_remove_servers(gearman_client_st *client)</b></dt> 

</dl><h2>DESCRIPTION</h2>
<p><b>gearman_client_add_server()</b> will add an additional <b>gearmand</b> server to the list of servers that the client will take work from.</p>
<p><b>gearman_client_remove_servers()</b> will remove all servers from the <b>gearman_client_st</b>.</p>
<p><b>gearman_client_add_servers()</b> takes a list of <b>gearmand</b> servers that will be parsed to provide servers for the client. The format for this is SERVER[:PORT][,SERVER[:PORT]]...</p> <dl> 
<dt><b>Examples of this are::</b></dt> 
<dd>10.0.0.1,10.0.0.2,10.0.0.3 localhost234,jobserver2.domain.com:7003,10.0.0.3</dd>
</dl><h2>RETURN VALUE</h2>
<p><b>gearman_client_add_server()</b> and <b>gearman_client_remove_servers()</b> return <b>gearman_return_t</b>.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p>
<p><b>See also:</b></p> <p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b> <b>gearman_client_st</b></p><h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
