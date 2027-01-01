---
title: "nvme_mi_admin_identify_ns_descs(2)"
name: "nvme_mi_admin_identify_ns_descs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_identify_ns_descs/"
description: "nvme_mi_admin_identify_ns_descs – Perform an Admin identify Namespace Identification Descriptor list command for a namespace"
---

<p>nvme_mi_admin_identify_ns_descs – Perform an Admin identify Namespace Identification Descriptor list command for a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_identify_ns_descs (nvme_mi_ctrl_t ctrl , __u32 nsid , struct nvme_ns_id_desc *descs );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to process identify command</dd> 
<dt>nsid</dt> 
<dd>Namespace ID</dd> 
<dt>descs</dt> 
<dd>Namespace Identification Descriptor list to populate</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform an Identify namespace identification description list command, setting the namespace identification description list in <i>descs</i></p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
