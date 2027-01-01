---
title: "nvme_ns_mgmt_delete_timeout(2)"
name: "nvme_ns_mgmt_delete_timeout"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_mgmt_delete_timeout/"
description: "nvme_ns_mgmt_delete_timeout – Delete a non attached namespace with timeout"
---

<p>nvme_ns_mgmt_delete_timeout – Delete a non attached namespace with timeout</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_mgmt_delete_timeout (int fd , __u32 nsid , __u32 timeout );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier to delete</dd> 
<dt>timeout</dt> 
<dd>Override the default timeout to this value in milliseconds; set to 0 to use the system default.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>It is recommended that a namespace being deleted is not attached to any controller. Use the <b>nvme_ns_detach_ctrls</b> first if the namespace is still attached.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
