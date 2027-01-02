---
title: "iscsi_session_tgt_reset_tmo_get(3)"
name: "iscsi_session_tgt_reset_tmo_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_tgt_reset_tmo_get/"
description: "iscsi_session_tgt_reset_tmo_get – Retrieve target response timeout value of of specified session"
---

<p>iscsi_session_tgt_reset_tmo_get – Retrieve target response timeout value of of specified session</p> <h2>SYNOPSIS</h2>
<pre><code>int32_t iscsi_session_tgt_reset_tmo_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the target response timeout value of specified iSCSI session. The target response timeout here means the seconds of time to wait for a target response before before failing the operation and trying session re-establishment. It could be controlled via this setting in iscsid.conf:</p> <h2>RETURN</h2>
<p>int32_t. -1 if not supported.</p>
