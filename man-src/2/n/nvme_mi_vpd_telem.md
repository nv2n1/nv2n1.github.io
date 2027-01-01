---
title: "nvme_mi_vpd_telem(2)"
name: "nvme_mi_vpd_telem"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_vpd_telem/"
description: "struct nvme_mi_vpd_telem – Vital Product Data Element Descriptor"
---

<p>struct nvme_mi_vpd_telem – Vital Product Data Element Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_vpd_telem {
__u8 type;
__u8 rev;
__u8 len;
__u8 data[0];
};</code></pre><h2>Members</h2>
<dl> 
<dt>type</dt> 
<dd>Type of the Element Descriptor</dd> 
<dt>rev</dt> 
<dd>Revision of the Element Descriptor</dd> 
<dt>len</dt> 
<dd>Number of bytes in the Element Descriptor</dd> 
<dt>data</dt> 
<dd>Type-specific information associated with the Element Descriptor</dd>
</dl>
