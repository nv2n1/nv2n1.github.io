---
title: "nvme_mi_aem_aeei_set_aeeid(2)"
name: "nvme_mi_aem_aeei_set_aeeid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_aeei_set_aeeid/"
description: "nvme_mi_aem_aeei_set_aeeid – set aeeid in the aeei field"
---

<p>nvme_mi_aem_aeei_set_aeeid – set aeeid in the aeei field</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_mi_aem_aeei_set_aeeid (struct nvme_mi_aem_enable_item *item , __u8 aeeid );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>item</dt> 
<dd>Pointer to <i>nvme_mi_aem_enable_item</i> to update the aeei field</dd> 
<dt>aeeid</dt> 
<dd>aeeid value to use</dd>
</dl>
