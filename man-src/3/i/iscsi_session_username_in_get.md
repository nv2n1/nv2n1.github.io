---
title: "iscsi_session_username_in_get(3)"
name: "iscsi_session_username_in_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_username_in_get/"
description: "iscsi_session_username_in_get – Retrieve authentication username of specified session."
---

<p>iscsi_session_username_in_get – Retrieve authentication username of specified session.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_session_username_in_get (struct iscsi_session *se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>se</dt> 
<dd>Pointer of 'struct iscsi_session'. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieve the inbound authentication username of specified iSCSI session. Currently open-iscsi only support CHAP authentication method. The inbound authentication here means the iSCSI initiator authenticates the iSCSI target using CHAP. It's controlled this setting in iscsid.conf:</p> <h2>RETURN</h2>
<p>const char *. Empty string if not using inbound CHAP authentication or failed to read authentication information. No need to free this memory, the resources will get freed by <b>iscsi_session_free</b> or <b>iscsi_sessions_free</b>.</p>
