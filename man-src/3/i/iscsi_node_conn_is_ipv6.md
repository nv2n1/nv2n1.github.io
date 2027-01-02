---
title: "iscsi_node_conn_is_ipv6(3)"
name: "iscsi_node_conn_is_ipv6"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_node_conn_is_ipv6/"
description: "iscsi_node_conn_is_ipv6 – Check whether specified node is using ipv6 connection."
---

<p>iscsi_node_conn_is_ipv6 – Check whether specified node is using ipv6 connection.</p> <h2>SYNOPSIS</h2>
<pre><code>bool iscsi_node_conn_is_ipv6 (struct iscsi_node *node);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>node</dt> 
<dd>Pointer of 'struct iscsi_node'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Check whether specified node is using ipv6 connection.</p> <h2>RETURN</h2>
<p>bool</p>
