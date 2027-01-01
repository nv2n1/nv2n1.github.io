---
title: "nvme_reachability_associations_log(2)"
name: "nvme_reachability_associations_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_reachability_associations_log/"
description: "struct nvme_reachability_associations_log – Reachability Associations Log"
---

<p>struct nvme_reachability_associations_log – Reachability Associations Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_reachability_associations_log {
__le64 chngc;
__le16 nrad;
__u8 rsvd10[6];
struct nvme_reachability_association_desc rad[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>chngc</dt> 
<dd>Change Count</dd> 
<dt>nrad</dt> 
<dd>Number of Reachability Association Descriptors</dd> 
<dt>rsvd10</dt> 
<dd>Reserved</dd> 
<dt>rad</dt> 
<dd>Reachability Association Descriptor List</dd>
</dl>
