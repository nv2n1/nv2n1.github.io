---
title: "iscsi_strerror(3)"
name: "iscsi_strerror"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_strerror/"
description: "iscsi_strerror – Convert error code to string."
---

<p>iscsi_strerror – Convert error code to string.</p> <h2>SYNOPSIS</h2>
<pre><code>const char * iscsi_strerror (int rc);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>rc</dt> 
<dd>int. Return code by libiscsiur functions. When provided error code is not a valid error code, return &quot;Invalid argument&quot;.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Convert error code (int) to string (const char *):</p>
<p>* LIBISCSI_OK -- &quot;OK&quot;</p>
<p>* LIBISCSI_ERR_BUG -- &quot;BUG of libopeniscsiusr library&quot;</p>
<p>* LIBISCSI_ERR_SESS_NOT_FOUND - &quot;Specified iSCSI session not found&quot;</p>
<p>* LIBISCSI_ERR_ACCESS - &quot;Permission deny&quot;</p>
<p>* LIBISCSI_ERR_NOMEM - &quot;Out of memory&quot;</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP - &quot;Could not lookup object in sysfs&quot;</p>
<p>* Other invalid error number -- &quot;Invalid argument&quot;</p> <h2>RETURN</h2>
<p>const char *. The meaning of provided error code. Don't free returned pointer.</p>
