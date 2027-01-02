---
title: "iscsi_iface_get(3)"
name: "iscsi_iface_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_iface_get/"
description: "iscsi_iface_get – Retrieve specified iSCSI interface."
---

<p>iscsi_iface_get – Retrieve specified iSCSI interface.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_iface_get (struct iscsi_context *ctx, const char *iface_name, struct iscsi_iface **iface);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>iface_name</dt> 
<dd>String. Name of iSCSI interface. Also the file name of configuration file &quot;/etc/iscsi/iface/&lt;iface_name&gt;&quot;. If this pointer is NULL or empty string, your program will be terminated by assert.</dd> 
<dt>iface</dt> 
<dd>Output pointer of 'struct iscsi_iface'. Its memory should be freed by <b>iscsi_iface_free</b>. If this pointer is NULL, your program will be terminated by assert.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves specified iSCSI interfaces by reading configuration from &quot;/etc/iscsi/iface/&lt;iface_name&gt;&quot;. To generate iSCSI interface configuration when new card installed, please use <b>iscsi_default_iface_setup</b>. Illegal configuration file will be treated as error LIBISCSI_ERR_IDBM. Configuration file not found will be treated as error LIBISCSI_ERR_INVAL.</p> <h2>RETURN</h2>
<p>int. Valid error codes are:</p>
<p>* LIBISCSI_OK</p>
<p>* LIBISCSI_ERR_BUG</p>
<p>* LIBISCSI_ERR_NOMEM</p>
<p>* LIBISCSI_ERR_ACCESS</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP</p>
<p>* LIBISCSI_ERR_IDBM</p>
<p>Error number could be converted to string by <b>iscsi_strerror</b>.</p>
