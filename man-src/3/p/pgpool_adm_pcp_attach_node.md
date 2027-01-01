---
title: "pgpool_adm_pcp_attach_node(3)"
name: "pgpool_adm_pcp_attach_node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgpool_adm_pcp_attach_node/"
description: "pgpool_adm_pcp_attach_node – a function to attach given node ID"
---

<p>pgpool_adm_pcp_attach_node – a function to attach given node ID</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_attach_node returns record(integer node_id, text host, integer port, text username, text password, out node_attached boolean);
pcp_attach_node returns record(integer node_id, text pcp_server, out node_attached boolean);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_attach_node</b> attaches a node to Pgpool-II.</p> <h2>ARGUMENTS</h2>
<p><i>node_id</i></p>
<p>The index of backend node to attach.</p>
<p><i>pcp_server</i></p>
<p>The foreign server name for pcp server.</p>
<p><b>Other arguments </b></p>
<p>See <b><a href="/docs/linux/man/1-pcp_common_options/">pcp_common_options</a></b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    test=# SELECT * FROM pcp_attach_node(node_id =&gt; 1, host =&gt; 'localhost', port =&gt; 11001, username =&gt; 't-ishii', password =&gt; 't-ishii');
    node_attached
    ---------------
    t
    (1 row)
   </pre>
