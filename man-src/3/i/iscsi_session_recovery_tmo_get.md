---
title: "iscsi_session_recovery_tmo_get(3)"
name: "iscsi_session_recovery_tmo_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_recovery_tmo_get/"
description: "iscsi_session_recovery_tmo_get – Retrieve recovery timeout value of specified session"
---

<p>iscsi_session_recovery_tmo_get – Retrieve recovery timeout value of specified session</p> <h2>SYNOPSIS</h2>
<pre><code>int32_t iscsi_session_recovery_tmo_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the recovery timeout value of specified iSCSI session. The recovery timeout here means the seconds of time to wait for session re-establishment before failing SCSI commands back to the application when running the Linux SCSI Layer error handler. It could be controlled via this setting in iscsid.conf:</p> <h2>RETURN</h2>
<p>int32_t. If the value is 0, IO will be failed immediately. If the value is less than 0, IO will remain queued until the session is logged back in, or until the user runs the logout command.</p>
