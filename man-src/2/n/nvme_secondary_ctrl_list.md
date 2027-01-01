---
title: "nvme_secondary_ctrl_list(2)"
name: "nvme_secondary_ctrl_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_secondary_ctrl_list/"
description: "struct nvme_secondary_ctrl_list – Secondary Controller List"
---

<p>struct nvme_secondary_ctrl_list – Secondary Controller List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_secondary_ctrl_list {
__u8 num;
__u8 rsvd[31];
struct nvme_secondary_ctrl sc_entry[NVME_ID_SECONDARY_CTRL_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>num</dt> 
<dd>Number of Identifiers</dd> 
<dt>rsvd</dt> 
<dd>Reserved</dd> 
<dt>sc_entry</dt> 
<dd>Secondary Controller Entry</dd>
</dl>
