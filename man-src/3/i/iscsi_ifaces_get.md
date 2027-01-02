---
title: "iscsi_ifaces_get(3)"
name: "iscsi_ifaces_get"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_ifaces_get/"
description: "iscsi_ifaces_get – Retrieve all iSCSI interfaces."
---

<p>iscsi_ifaces_get – Retrieve all iSCSI interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_ifaces_get (struct iscsi_context *ctx, struct iscsi_iface ***ifaces, uint32_t *iface_count);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>ifaces</dt> 
<dd>Output pointer of 'struct iscsi_iface' pointer array. Its memory should be freed by <b>iscsi_ifaces_free</b>. If this pointer is NULL, your program will be terminated by assert.</dd> 
<dt>iface_count</dt> 
<dd>Output pointer of uint32_t. Will store the size of</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Retrieves all iSCSI interfaces. For the properties of 'struct iscsi_iface', please refer to the functions defined in 'libopeniscsiusr_iface.h' file. The returned results contains default iSCSI interfaces(iser and iscsi_tcp) and iSCSI interfaces configured in &quot;/etc/iscsi/ifaces/&quot;. Illegal configuration file will be skipped and warned. To generate iSCSI interface configuration when new card installed, please use <b>iscsi_default_iface_setup</b>.</p> <h2>RETURN</h2>
<p>int. Valid error codes are:</p>
<p>* LIBISCSI_OK</p>
<p>* LIBISCSI_ERR_BUG</p>
<p>* LIBISCSI_ERR_NOMEM</p>
<p>* LIBISCSI_ERR_ACCESS</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP</p>
<p>Error number could be converted to string by <b>iscsi_strerror</b>.</p>
