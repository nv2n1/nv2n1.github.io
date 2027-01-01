---
title: "nvme_mi_vpd_tra(2)"
name: "nvme_mi_vpd_tra"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_vpd_tra/"
description: "struct nvme_mi_vpd_tra – Vital Product Data Topology MultiRecord"
---

<p>struct nvme_mi_vpd_tra – Vital Product Data Topology MultiRecord</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_vpd_tra {
__u8 vn;
__u8 rsvd6;
__u8 ec;
struct nvme_mi_vpd_telem elems[0];
};</code></pre><h2>Members</h2>
<dl> 
<dt>vn</dt> 
<dd>Version Number</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd> 
<dt>ec</dt> 
<dd>Element Count</dd> 
<dt>elems</dt> 
<dd>Element Descriptor</dd>
</dl>
