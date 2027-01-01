---
title: "pgpool_adm_pcp_node_count(3)"
name: "pgpool_adm_pcp_node_count"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgpool_adm_pcp_node_count/"
description: "pgpool_adm_pcp_node_count – a function to retrieves number of backend nodes."
---

<p>pgpool_adm_pcp_node_count – a function to retrieves number of backend nodes.</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_node_count returns integer(text host, integer port, text username, text password);
pcp_node_count returns integer(text pcp_server);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_node_count</b> retrieves number of DB nodes.</p> <h2>ARGUMENTS</h2>
<p><i>pcp_server</i></p>
<p>The foreign server name for pcp server.</p>
<p><b>Other arguments </b></p>
<p>See <b><a href="/docs/linux/man/1-pcp_common_options/">pcp_common_options</a></b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    test=# SELECT * FROM pcp_node_count(host =&gt; 'localhost', port =&gt; 11001, username =&gt; 't-ishii', password =&gt; 't-ishii');
    node_count
    ------------
    2
    (1 row)
   </pre>
