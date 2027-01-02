---
title: "iscsi_session_get(3)"
name: "iscsi_session_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_session_get/"
description: "iscsi_session_get – Retrieve specified iSCSI sessions."
---

<p>iscsi_session_get – Retrieve specified iSCSI sessions.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_session_get (struct iscsi_context *ctx, uint32_t sid, struct iscsi_session **se);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>sid</dt> 
<dd>uint32_t, iSCSI session ID.</dd> 
<dt>se</dt> 
<dd>Output pointer of 'struct iscsi_session' pointer. Its memory should be freed by <b>iscsi_session_free</b>. If this pointer is NULL, your program will be terminated by assert. If specified iSCSI session does not exist, this pointer will be set to NULL with LIBISCSI_OK returned.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves specified iSCSI sessions. For the properties of</p> <h2>RETURN</h2>
<p>int. Valid error codes are:</p>
<p>* LIBISCSI_OK</p>
<p>* LIBISCSI_ERR_BUG</p>
<p>* LIBISCSI_ERR_NOMEM</p>
<p>* LIBISCSI_ERR_ACCESS</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP</p>
<p>* LIBISCSI_ERR_SESS_NOT_FOUND</p>
<p>Error number could be converted to string by <b>iscsi_strerror</b>.</p>
