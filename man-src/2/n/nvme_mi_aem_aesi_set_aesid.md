---
title: "nvme_mi_aem_aesi_set_aesid(2)"
name: "nvme_mi_aem_aesi_set_aesid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_aesi_set_aesid/"
description: "nvme_mi_aem_aesi_set_aesid – set aesid in the aesi field"
---

<p>nvme_mi_aem_aesi_set_aesid – set aesid in the aesi field</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_mi_aem_aesi_set_aesid (struct nvme_mi_aem_supported_item *item , __u8 aesid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>item</dt> 
<dd>Pointer to <i>nvme_mi_aem_supported_item</i> to update the aesi field</dd> 
<dt>aesid</dt> 
<dd>aesid value to use</dd>
</dl>
