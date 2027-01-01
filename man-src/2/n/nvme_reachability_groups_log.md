---
title: "nvme_reachability_groups_log(2)"
name: "nvme_reachability_groups_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_reachability_groups_log/"
description: "struct nvme_reachability_groups_log – Reachability Groups Log"
---

<p>struct nvme_reachability_groups_log – Reachability Groups Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_reachability_groups_log {
__le64 chngc;
__le16 nrgd;
__u8 rsvd10[6];
struct nvme_reachability_group_desc rgd[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>chngc</dt> 
<dd>Change Count</dd> 
<dt>nrgd</dt> 
<dd>Number of Reachability Group Descriptors</dd> 
<dt>rsvd10</dt> 
<dd>Reserved</dd> 
<dt>rgd</dt> 
<dd>Reachability Group Descriptor List</dd>
</dl>
