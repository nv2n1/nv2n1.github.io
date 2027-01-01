---
title: "pgpool_adm_pcp_detach_node(3)"
name: "pgpool_adm_pcp_detach_node"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pgpool_adm_pcp_detach_node/"
description: "pgpool_adm_pcp_detach_node – a function to detach given node ID"
---

<p>pgpool_adm_pcp_detach_node – a function to detach given node ID</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_detach_node returns record(integer node_id, boolean gracefully, text host, integer port, text username, text password, out node_detached boolean);
pcp_detach_node returns record(integer node_id, boolean gracefully, text pcp_server, out node_detached boolean);</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_detach_node</b> detaches a node from Pgpool-II.</p> <h2>ARGUMENTS</h2>
<p><i>node_id</i></p>
<p>The index of backend node to detach.</p>
<p><i>gracefully</i></p>
<p>If true, wait for all session of pgpool-II terminates.</p>
<p><i>pcp_server</i></p>
<p>The foreign server name for pcp server.</p>
<p><b>Other arguments </b></p>
<p>See <b><a href="/docs/linux/man/1-pcp_common_options/">pcp_common_options</a></b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    test=# SELECT * FROM pcp_detach_node(node_id =&gt; 1, gracefully =&gt; 'false', host =&gt; 'localhost', port =&gt; 11001, username =&gt; 't-ishii', password =&gt; 't-ishii');
    node_detached
    ---------------
    t
    (1 row)
   </pre>
