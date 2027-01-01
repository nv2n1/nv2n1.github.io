---
title: "nvme_zns_lbafe(2)"
name: "nvme_zns_lbafe"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_lbafe/"
description: "struct nvme_zns_lbafe – LBA Format Extension Data Structure"
---

<p>struct nvme_zns_lbafe – LBA Format Extension Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_lbafe {
__le64 zsze;
__u8 zdes;
__u8 rsvd9[7];
};</code></pre><h2>Members</h2>
<dl> 
<dt>zsze</dt> 
<dd>Zone Size</dd> 
<dt>zdes</dt> 
<dd>Zone Descriptor Extension Size</dd> 
<dt>rsvd9</dt> 
<dd>reserved</dd>
</dl>
