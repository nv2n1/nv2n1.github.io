---
title: "nvme_mi_aem_aeolli_set_aeoltl(2)"
name: "nvme_mi_aem_aeolli_set_aeoltl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_aeolli_set_aeoltl/"
description: "nvme_mi_aem_aeolli_set_aeoltl – set aeoltl in the aeolli field"
---

<p>nvme_mi_aem_aeolli_set_aeoltl – set aeoltl in the aeolli field</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_mi_aem_aeolli_set_aeoltl (struct nvme_mi_aem_occ_list_hdr *hdr , __u32 aeoltl );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>hdr</dt> 
<dd>Pointer to <i>nvme_mi_aem_occ_list_hdr</i> to set the aeolli field</dd> 
<dt>aeoltl</dt> 
<dd>aeoltl value to use</dd>
</dl>
