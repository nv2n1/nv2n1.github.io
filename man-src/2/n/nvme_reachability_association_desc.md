---
title: "nvme_reachability_association_desc(2)"
name: "nvme_reachability_association_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_reachability_association_desc/"
description: "struct nvme_reachability_association_desc – Reachability Association Descriptor"
---

<p>struct nvme_reachability_association_desc – Reachability Association Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_reachability_association_desc {
__le32 rasid;
__le32 nrid;
__le64 chngc;
__u8 rac;
__u8 rsvd17[15];
__le32 rgid[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rasid</dt> 
<dd>Reachability Association ID</dd> 
<dt>nrid</dt> 
<dd>Number of RGID Values</dd> 
<dt>chngc</dt> 
<dd>Change Count</dd> 
<dt>rac</dt> 
<dd>Reachability Association Characteristics</dd> 
<dt>rsvd17</dt> 
<dd>Reserved</dd> 
<dt>rgid</dt> 
<dd>Reachability Group Identifier List</dd>
</dl>
