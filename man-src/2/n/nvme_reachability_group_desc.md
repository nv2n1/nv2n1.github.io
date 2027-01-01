---
title: "nvme_reachability_group_desc(2)"
name: "nvme_reachability_group_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_reachability_group_desc/"
description: "struct nvme_reachability_group_desc – Reachability Group Descriptor"
---

<p>struct nvme_reachability_group_desc – Reachability Group Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_reachability_group_desc {
__le32 rgid;
__le32 nnid;
__le64 chngc;
__u8 rsvd16[16];
__le32 nsid[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rgid</dt> 
<dd>Reachability Group ID</dd> 
<dt>nnid</dt> 
<dd>Number of NSID Values</dd> 
<dt>chngc</dt> 
<dd>Change Count</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd> 
<dt>nsid</dt> 
<dd>Namespace Identifier List</dd>
</dl>
