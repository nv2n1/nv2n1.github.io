---
title: "nvme_mi_aem_enable_item(2)"
name: "nvme_mi_aem_enable_item"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_enable_item/"
description: "struct nvme_mi_aem_enable_item – AE Enabled item entry"
---

<p>struct nvme_mi_aem_enable_item – AE Enabled item entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_enable_item {
__u8 aeel;
__le16 aeei;
};</code></pre><h2>Members</h2>
<dl> 
<dt>aeel</dt> 
<dd>AE Enable Length (length of this structure which is 3)</dd> 
<dt>aeei</dt> 
<dd>AE Enable Info</dd>
</dl>
