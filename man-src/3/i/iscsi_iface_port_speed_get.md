---
title: "iscsi_iface_port_speed_get(3)"
name: "iscsi_iface_port_speed_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_port_speed_get/"
description: "iscsi_iface_port_speed_get – Retrieve network port speed of specified iSCSI interface"
---

<p>iscsi_iface_port_speed_get – Retrieve network port speed of specified iSCSI interface</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_iface_port_speed_get (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the network port speed of specified iSCSI interface. Returned string format is '[0-9]+ [MGT]bps', example: '10 Mbps' or '10 Gbps'.</p> <h2>RETURN</h2>
<p>const char *. Set to &quot;unknown&quot; if unknown. No need to free this memory, the resources will get freed by <b>iscsi_session_free</b> or <b>iscsi_sessions_free</b>.</p>
