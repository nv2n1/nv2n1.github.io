---
title: "nvme_mi_aem_enable_list(2)"
name: "nvme_mi_aem_enable_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_enable_list/"
description: "struct nvme_mi_aem_enable_list – AE enable list sent with SET CONFIG Asyncronous Event"
---

<p>struct nvme_mi_aem_enable_list – AE enable list sent with SET CONFIG Asyncronous Event</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_enable_list {
struct nvme_mi_aem_enable_list_header hdr;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>AE enable list header</dd>
</dl> <h2>Description</h2>
<p>Following this header should be hdr.numaee entries of nvme_mi_aem_enable_item structures</p>
