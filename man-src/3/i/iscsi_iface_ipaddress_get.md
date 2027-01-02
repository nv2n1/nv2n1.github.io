---
title: "iscsi_iface_ipaddress_get(3)"
name: "iscsi_iface_ipaddress_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_ipaddress_get/"
description: "iscsi_iface_ipaddress_get – Retrieve IP address of specified iSCSI interface"
---

<p>iscsi_iface_ipaddress_get – Retrieve IP address of specified iSCSI interface</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_iface_ipaddress_get (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the IP address of specified iSCSI interface.</p> <h2>RETURN</h2>
<p>const char *. No need to free this memory, the resources will get freed by <b>iscsi_session_free</b> or <b>iscsi_sessions_free</b>.</p>
