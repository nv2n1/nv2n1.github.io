---
title: "nvme_fdp_ruh_status_desc(2)"
name: "nvme_fdp_ruh_status_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_ruh_status_desc/"
description: "struct nvme_fdp_ruh_status_desc – Reclaim Unit Handle Status Descriptor"
---

<p>struct nvme_fdp_ruh_status_desc – Reclaim Unit Handle Status Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fdp_ruh_status_desc {
__le16 pid;
__le16 ruhid;
__le32 earutr;
__le64 ruamw;
__u8 rsvd16[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>pid</dt> 
<dd>Placement Identifier</dd> 
<dt>ruhid</dt> 
<dd>Reclaim Unit Handle Identifier</dd> 
<dt>earutr</dt> 
<dd>Estimated Active Reclaim Unit Time Remaining</dd> 
<dt>ruamw</dt> 
<dd>Reclaim Unit Available Media Writes</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd>
</dl>
