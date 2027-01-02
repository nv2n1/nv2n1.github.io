---
title: "iscsi_nodes_get(3)"
name: "iscsi_nodes_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_nodes_get/"
description: "iscsi_nodes_get – Retrieve all iSCSI nodes."
---

<p>iscsi_nodes_get – Retrieve all iSCSI nodes.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_nodes_get (struct iscsi_context *ctx, struct iscsi_node ***nodes, uint32_t *node_count);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>nodes</dt> 
<dd>Output pointer of 'struct iscsi_node' pointer array. Its memory should be freed by <b>iscsi_nodes_free</b>. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>node_count</dt> 
<dd>Output pointer of uint32_t. Will store the size of</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves all iSCSI nodes. For the properties of 'struct iscsi_node', please refer to the functions defined in 'libopeniscsiusr_node.h' file. The returned results contains iSCSI nodes configured in &quot;/etc/iscsi/nodes/&quot;. Illegal configuration file will be skipped and warned. The returned 'struct iscsi_node' pointer array is sorted by target name, connection address, connection port and interface.</p> <h2>RETURN</h2>
<p>int. Valid error codes are:</p>
<p>* LIBISCSI_OK</p>
<p>* LIBISCSI_ERR_BUG</p>
<p>* LIBISCSI_ERR_NOMEM</p>
<p>* LIBISCSI_ERR_ACCESS</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP</p>
<p>* LIBISCSI_ERR_IDBM</p>
<p>Error number could be converted to string by <b>iscsi_strerror</b>.</p>
