---
title: "nvme_mi_aem_supported_list(2)"
name: "nvme_mi_aem_supported_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_supported_list/"
description: "struct nvme_mi_aem_supported_list – AE Supported List received with GET CONFIG Asynchronous Event"
---

<p>struct nvme_mi_aem_supported_list – AE Supported List received with GET CONFIG Asynchronous Event</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_supported_list {
struct nvme_mi_aem_supported_list_header hdr;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>AE supported list header</dd>
</dl> <h2>Description</h2>
<p>Following this header should be hdr.numaes entries of nvme_mi_aem_supported_item structures</p>
