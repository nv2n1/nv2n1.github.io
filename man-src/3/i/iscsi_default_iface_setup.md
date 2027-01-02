---
title: "iscsi_default_iface_setup(3)"
name: "iscsi_default_iface_setup"
section: "3"
letter: "i"
url: "/docs/linux/man/3-iscsi_default_iface_setup/"
description: "iscsi_default_iface_setup – Setup default iSCSI interfaces."
---

<p>iscsi_default_iface_setup – Setup default iSCSI interfaces.</p> <h2>SYNOPSIS</h2>
<pre><code>int iscsi_default_iface_setup (struct iscsi_context *ctx);</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctx</dt> 
<dd>Pointer of 'struct iscsi_context'.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Setup default iSCSI interfaces for iSCSI TCP, iSER and iSCSI hardware offload cards. It is required after new iSCSI hardware offload card installed.</p>
<p>Below kernel modules will be loaded when required by this function:</p>
<p>* cxgb3i * cxgb4i * bnx2i</p>
<p>It will also create configuration files for iSCSI hardware offload cards in /etc/iscsi/ifaces/&lt;iface_name&gt;.</p> <h2>RETURN</h2>
<p>int. Valid error codes are:</p>
<p>* LIBISCSI_OK</p>
<p>* LIBISCSI_ERR_BUG</p>
<p>* LIBISCSI_ERR_NOMEM</p>
<p>* LIBISCSI_ERR_ACCESS</p>
<p>* LIBISCSI_ERR_SYSFS_LOOKUP</p>
<p>* LIBISCSI_ERR_IDBM</p>
<p>Error number could be converted to string by <b>iscsi_strerror</b>.</p>
