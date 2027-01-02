---
title: "iscsi_session_port_get(3)"
name: "iscsi_session_port_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_port_get/"
description: "iscsi_session_port_get – Retrieve iSCSI target port of specified session"
---

<p>iscsi_session_port_get – Retrieve iSCSI target port of specified session</p> <h2>SYNOPSIS</h2>
<pre><code>int32_t iscsi_session_port_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the iSCSI target port of specified iSCSI session.</p> <h2>RETURN</h2>
<p>int32_t. -1 if not supported.</p>
