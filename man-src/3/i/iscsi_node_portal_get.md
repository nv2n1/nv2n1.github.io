---
title: "iscsi_node_portal_get(3)"
name: "iscsi_node_portal_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_node_portal_get/"
description: "iscsi_node_portal_get – Retrieve connection portal of specified iSCSI node."
---

<p>iscsi_node_portal_get – Retrieve connection portal of specified iSCSI node.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_node_portal_get (struct iscsi_node *node);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>node</dt> 
<dd>Pointer of 'struct iscsi_node'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the iscsi connection target portal of specified iSCSI node. Just a combination of <b>iscsi_node_conn_address_get</b> and <b>iscsi_node_conn_port_get</b>.</p> <h2>EXAMPLES</h2>
<p>&quot;192.168.1.1:3260&quot; and &quot;[::1]:3260&quot;</p> <h2>RETURN</h2>
<p>const char *. No need to free this memory, the resources will get freed by <b>iscsi_node_free</b> or <b>iscsi_nodes_free</b>.</p>
