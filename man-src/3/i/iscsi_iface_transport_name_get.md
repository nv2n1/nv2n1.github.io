---
title: "iscsi_iface_transport_name_get(3)"
name: "iscsi_iface_transport_name_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_transport_name_get/"
description: "iscsi_iface_transport_name_get – Retrieve transport name of specified iSCSI interface"
---

<p>iscsi_iface_transport_name_get – Retrieve transport name of specified iSCSI interface</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_iface_transport_name_get (struct iscsi_iface *iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>iface</dt> 
<dd>Pointer of 'struct iscsi_iface'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the transport name of specified iSCSI interface.</p> <h2>EXAMPLES</h2>
<p>* &quot;tcp&quot; (Software iSCSI over TCP/IP) * &quot;iser&quot; (Software iSCSI over infinniband * &quot;qla4xxx&quot; (Qlogic QLA4XXX HBAs) * &quot;bnx2i&quot; (Broadcom bnx iSCSI HBAs); * &quot;cxgb3i&quot; (Chelsio cxgb S3 iSCSI HBAs);</p> <h2>RETURN</h2>
<p>const char *. No need to free this memory, the resources will get freed by <b>iscsi_session_free</b> or <b>iscsi_sessions_free</b>.</p>
