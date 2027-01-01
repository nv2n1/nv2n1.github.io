---
title: "pcp_node_count(1)"
name: "pcp_node_count"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pcp_node_count/"
description: "pcp_node_count – displays the total number of database nodes"
---

<p>pcp_node_count – displays the total number of database nodes</p> <h2>SYNOPSIS</h2>
<pre><code>pcp_node_count [option...]</code></pre><h2>DESCRIPTION</h2>
<p><b>pcp_node_count</b> displays the total number of database nodes defined in pgpool.conf. It does not distinguish between nodes status, ie attached/detached. ALL nodes are counted.</p> <h2>OPTIONS</h2>
<p>See <b>pcp_common_options</b>(1).</p> <h2>EXAMPLE</h2>
<p>Here is an example output:</p>
 <pre>    $ pcp_node_count -p 11001
    Password:
    2
   </pre>
