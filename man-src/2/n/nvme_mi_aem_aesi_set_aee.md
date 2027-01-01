---
title: "nvme_mi_aem_aesi_set_aee(2)"
name: "nvme_mi_aem_aesi_set_aee"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_aesi_set_aee/"
description: "nvme_mi_aem_aesi_set_aee – set aee in the aesi field"
---

<p>nvme_mi_aem_aesi_set_aee – set aee in the aesi field</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_mi_aem_aesi_set_aee (struct nvme_mi_aem_supported_item *item , bool enabled );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>item</dt> 
<dd>Pointer to <i>nvme_mi_aem_supported_item</i> to update the aesi field</dd> 
<dt>enabled</dt> 
<dd>aee value to use</dd>
</dl>
