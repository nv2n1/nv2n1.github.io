---
title: "iscsi_session_sid_get(3)"
name: "iscsi_session_sid_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_sid_get/"
description: "iscsi_session_sid_get – Retrieve iSCSI session ID of specified session."
---

<p>iscsi_session_sid_get – Retrieve iSCSI session ID of specified session.</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t iscsi_session_sid_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve iSCSI session ID. The session ID here is the integer used in '/sys/class/iscsi_session/session&lt;session_id&gt;/'</p> <h2>RETURN</h2>
<p>uint32_t.</p>
