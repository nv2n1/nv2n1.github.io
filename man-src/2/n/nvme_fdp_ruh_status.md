---
title: "nvme_fdp_ruh_status(2)"
name: "nvme_fdp_ruh_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_ruh_status/"
description: "struct nvme_fdp_ruh_status – Reclaim Unit Handle Status"
---

<p>struct nvme_fdp_ruh_status – Reclaim Unit Handle Status</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_ruh_status {
__u8 rsvd0[14];
__le16 nruhsd;
struct nvme_fdp_ruh_status_desc ruhss[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rsvd0</dt> 
<dd>Reserved</dd> 
<dt>nruhsd</dt> 
<dd>Number of Reclaim Unit Handle Status Descriptors</dd> 
<dt>ruhss</dt> 
<dd>Reclaim Unit Handle Status descriptors</dd>
</dl>
