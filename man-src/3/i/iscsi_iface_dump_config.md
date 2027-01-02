---
title: "iscsi_iface_dump_config(3)"
name: "iscsi_iface_dump_config"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_dump_config/"
description: "iscsi_iface_dump_config – Dump all configurations of specified iSCSI interface."
---

<p>iscsi_iface_dump_config – Dump all configurations of specified iSCSI interface.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_iface_dump_config (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Dump all configurations of specified iSCSI interface. Will skip empty configuration so that output string could be saved directly to /etc/iscsi/ifaces/&lt;iface_name&gt; file.</p> <h2>RETURN</h2>
<p>const char *. Need to free this memory by <b>free</b>.</p>
