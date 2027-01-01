---
title: "nvme_zns_id_ctrl(2)"
name: "nvme_zns_id_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_id_ctrl/"
description: "struct nvme_zns_id_ctrl – I/O Command Set Specific Identify Controller Data Structure for the Zoned Namespace Command Set"
---

<p>struct nvme_zns_id_ctrl – I/O Command Set Specific Identify Controller Data Structure for the Zoned Namespace Command Set</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_id_ctrl {
__u8 zasl;
__u8 rsvd1[4095];
};</code></pre><h2>Members</h2>
<dl> 
<dt>zasl</dt> 
<dd>Zone Append Size Limit</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd>
</dl>
