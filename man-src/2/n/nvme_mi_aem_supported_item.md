---
title: "nvme_mi_aem_supported_item(2)"
name: "nvme_mi_aem_supported_item"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_supported_item/"
description: "struct nvme_mi_aem_supported_item – AE Supported List Item"
---

<p>struct nvme_mi_aem_supported_item – AE Supported List Item</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_supported_item {
__u8 aesl;
__le16 aesi;
};</code></pre><h2>Members</h2>
<dl> 
<dt>aesl</dt> 
<dd>AE supported list item length</dd> 
<dt>aesi</dt> 
<dd>AE supported info</dd>
</dl> <h2>Description</h2>
<p>Following this header should be hdr.numaes entries of nvme_mi_aem_supported_item structures</p>
