---
title: "iscsi_session_persistent_port_get(3)"
name: "iscsi_session_persistent_port_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_persistent_port_get/"
description: "iscsi_session_persistent_port_get – Retrieve iSCSI target persistent port of specified session"
---

<p>iscsi_session_persistent_port_get – Retrieve iSCSI target persistent port of specified session</p> <h2>SYNOPSIS</h2>
<pre><code>int32_t iscsi_session_persistent_port_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the iSCSI target persistent port of specified iSCSI session. The 'persistent port' is the network port where iSCSI initiator send initial request. When iSCSI redirection in use, this port might not be the network port used for actual iSCSI transaction. Please use `<b>iscsi_session_port_get</b>` for target network address of iSCSI transaction.</p> <h2>RETURN</h2>
<p>int32_t. -1 if not supported.</p>
