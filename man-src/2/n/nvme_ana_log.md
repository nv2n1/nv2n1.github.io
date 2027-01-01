---
title: "nvme_ana_log(2)"
name: "nvme_ana_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ana_log/"
description: "struct nvme_ana_log – Asymmetric Namespace Access Log"
---

<p>struct nvme_ana_log – Asymmetric Namespace Access Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ana_log {
__le64 chgcnt;
__le16 ngrps;
__u8 rsvd10[6];
struct nvme_ana_group_desc descs[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>chgcnt</dt> 
<dd>Change Count</dd> 
<dt>ngrps</dt> 
<dd>Number of ANA Group Descriptors</dd> 
<dt>rsvd10</dt> 
<dd>Reserved</dd> 
<dt>descs</dt> 
<dd>ANA Group Descriptor</dd>
</dl>
