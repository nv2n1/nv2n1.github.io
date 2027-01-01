---
title: "nvme_mi_aem_aeolli_get_aeoltl(2)"
name: "nvme_mi_aem_aeolli_get_aeoltl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_aeolli_get_aeoltl/"
description: "nvme_mi_aem_aeolli_get_aeoltl – return aeoltl from aeolli field"
---

<p>nvme_mi_aem_aeolli_get_aeoltl – return aeoltl from aeolli field</p> <h2>SYNOPSIS</h2>
<pre><code>__u32 nvme_mi_aem_aeolli_get_aeoltl (__u8 *aeolli );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>aeolli</dt> 
<dd>Pointer to 3 byte aeolli field from <i>nvme_mi_aem_occ_list_hdr</i></dd>
</dl> <h2>RETURN</h2>
<p>aeoltl value</p>
