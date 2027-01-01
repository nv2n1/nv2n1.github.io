---
title: "nvme_ns_mgmt_create(2)"
name: "nvme_ns_mgmt_create"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_mgmt_create/"
description: "nvme_ns_mgmt_create – Create a non attached namespace"
---

<p>nvme_ns_mgmt_create – Create a non attached namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_mgmt_create (int fd , struct nvme_id_ns *ns , __u32 *nsid , __u32 timeout , __u8 csi , struct nvme_ns_mgmt_host_sw_specified *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>ns</dt> 
<dd>Namespace identification that defines ns creation parameters</dd> 
<dt>nsid</dt> 
<dd>On success, set to the namespace id that was created</dd> 
<dt>timeout</dt> 
<dd>Override the default timeout to this value in milliseconds; set to 0 to use the system default.</dd> 
<dt>csi</dt> 
<dd>Command Set Identifier</dd> 
<dt>data</dt> 
<dd>Host Software Specified Fields that defines ns creation parameters</dd>
</dl> <h2>DESCRIPTION</h2>
<p>On successful creation, the namespace exists in the subsystem, but is not attached to any controller. Use the <b>nvme_ns_attach_ctrls</b> to assign the namespace to one or more controllers.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
