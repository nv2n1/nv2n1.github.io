---
title: "nvme_mi_admin_identify_allocated_ns(2)"
name: "nvme_mi_admin_identify_allocated_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_allocated_ns/"
description: "nvme_mi_admin_identify_allocated_ns – Perform an Admin identify command for an allocated namespace"
---

<p>nvme_mi_admin_identify_allocated_ns – Perform an Admin identify command for an allocated namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_allocated_ns (nvme_mi_ctrl_t ctrl , __u32 nsid , struct nvme_id_ns *ns );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>nsid</dt> 
<dd>namespace ID</dd> 
<dt>ns</dt> 
<dd>Namespace identification to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify (namespace) command, setting the namespace id data in <i>ns</i>.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
