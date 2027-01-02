---
title: "iscsi_node_conn_port_get(3)"
name: "iscsi_node_conn_port_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_node_conn_port_get/"
description: "iscsi_node_conn_port_get – Retrieve connection port of specified iSCSI node."
---

<p>iscsi_node_conn_port_get – Retrieve connection port of specified iSCSI node.</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t iscsi_node_conn_port_get (struct iscsi_node *node);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>node</dt> 
<dd>Pointer of 'struct iscsi_node'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the iscsi connection target port of specified iSCSI node.</p> <h2>EXAMPLES</h2>
<p>&quot;3260&quot;</p> <h2>RETURN</h2>
<p>uint32_t</p>
