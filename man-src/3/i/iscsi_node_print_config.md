---
title: "iscsi_node_print_config(3)"
name: "iscsi_node_print_config"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_node_print_config/"
description: "iscsi_node_print_config – Print all configurations of specified iSCSI node to STDOUT."
---

<p>iscsi_node_print_config – Print all configurations of specified iSCSI node to STDOUT.</p> <h2>SYNOPSIS</h2>
<pre><code>void iscsi_node_print_config (struct iscsi_node *node, bool show_secret);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>node</dt> 
<dd>Pointer of 'struct iscsi_node'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>show_secret</dt> 
<dd>Whether show CHAP secret. If set as false, will show password as &quot;********&quot;</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Print all configurations of specified iSCSI node. For empty configuration, it will be shown as &quot;name = &lt;empty&gt;&quot;.</p> <h2>RETURN</h2>
<p>void</p>
