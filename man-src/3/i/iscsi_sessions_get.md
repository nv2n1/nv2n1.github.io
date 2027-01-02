---
title: "iscsi_sessions_get(3)"
name: "iscsi_sessions_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_sessions_get/"
description: "iscsi_sessions_get – Retrieve all iSCSI sessions."
---

<p>iscsi_sessions_get – Retrieve all iSCSI sessions.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_sessions_get (struct iscsi_context *ctx, struct iscsi_session ***ses, uint32_t *se_count);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>ses</dt> 
<dd>Output pointer of 'struct iscsi_session' pointer array. Its memory should be freed by <b>iscsi_sessions_free</b>. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>se_count</dt> 
<dd>Output pointer of uint32_t. Will store the size of</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves all iSCSI sessions. For the properties of 'struct iscsi_session', please refer to the functions defined in 'libopeniscsiusr_session.h' file.</p> <h2>RETURN</h2>
<p>int. Valid error codes are:</p>
<p>* LIBISCSI_OK</p>
<p>* LIBISCSI_ERR_BUG</p>
<p>* LIBISCSI_ERR_NOMEM</p>
<p>* LIBISCSI_ERR_ACCESS</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP</p>
<p>Error number could be converted to string by <b>iscsi_strerror</b>.</p>
