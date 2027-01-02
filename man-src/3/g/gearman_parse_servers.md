---
title: "gearman_parse_servers(3)"
name: "gearman_parse_servers"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gearman_parse_servers/"
description: "gearman_parse_servers – Gearmand Documentation, http://gearman.info/"
---

<p>gearman_parse_servers – Gearmand Documentation, http://gearman.info/</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libgearman/gearman.h&gt;</code></pre><dl> 
<dt><b>type gearman_parse_server_fn</b></dt> 

</dl><dl> 
<dt><b>gearman_return_t gearman_parse_servers(const char *servers, gearman_parse_server_fn *function, void *context)</b></dt> 

</dl><p>Link with -lgearman</p><h2>DESCRIPTION</h2>
<p><b>gearman_parse_servers()</b> parses a list of servers and call the <b>gearman_parse_server_fn()</b> for each server.</p> <h2>RETURN VALUE</h2>
<p>A value of type <b>gearman_return_t</b> is returned. On success that value will be <b>GEARMAN_SUCCESS</b>. Use gearman_strerror to translate this value to a printable string.</p> <h2>HOME</h2>
<p>To find out more information please check: &lt;http://gearman.info/&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-gearmand/">gearmand</a>(8)</b> <b>libgearman(3)</b></p> <h2>Author</h2>
<p>Data Differential http://www.datadifferential.com/</p> <h2>Copyright</h2>
<p>2011-2014, Data Differential, http://www.datadifferential.com/</p>
