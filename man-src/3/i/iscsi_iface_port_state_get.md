---
title: "iscsi_iface_port_state_get(3)"
name: "iscsi_iface_port_state_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_port_state_get/"
description: "iscsi_iface_port_state_get – Retrieve network port state of specified iSCSI interface"
---

<p>iscsi_iface_port_state_get – Retrieve network port state of specified iSCSI interface</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_iface_port_state_get (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the network port state of specified iSCSI interface.</p> <h2>RETURN</h2>
<p>const char *. Possible values are :</p>
<p>* &quot;LINK_UP&quot;</p>
<p>* &quot;LINK_DOWN&quot;</p>
<p>* &quot;unknown&quot;</p>
<p>No need to free this memory, the resources will get freed by <b>iscsi_session_free</b> or <b>iscsi_sessions_free</b>.</p>
