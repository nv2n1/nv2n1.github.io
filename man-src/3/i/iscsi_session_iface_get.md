---
title: "iscsi_session_iface_get(3)"
name: "iscsi_session_iface_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_iface_get/"
description: "iscsi_session_iface_get – Retrieve iSCSI interface information of specified session"
---

<p>iscsi_session_iface_get – Retrieve iSCSI interface information of specified session</p> <h2>SYNOPSIS</h2>
<pre><code>struct iscsi_iface * iscsi_session_iface_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the iSCSI interface information of specified iSCSI session. For the properties of 'struct iscsi_iface', please refer to the functions defined in 'libopeniscsiusr_iface.h' file.</p> <h2>RETURN</h2>
<p>Pointer of 'struct iscsi_iface'. NULL if not supported. No need to free this memory, the resources will get freed by <b>iscsi_session_free</b> or <b>iscsi_sessions_free</b>.</p>
