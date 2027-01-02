---
title: "iscsi_iface_print_config(3)"
name: "iscsi_iface_print_config"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_print_config/"
description: "iscsi_iface_print_config – Print all configurations of specified iSCSI interface to STDOUT."
---

<p>iscsi_iface_print_config – Print all configurations of specified iSCSI interface to STDOUT.</p> <h2>SYNOPSIS</h2>
<pre><code>void iscsi_iface_print_config (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Print all configurations of specified iSCSI interface. For empty configuration, it will be shown as &quot;name = &lt;empty&gt;&quot;.</p> <h2>RETURN</h2>
<p>void</p>
