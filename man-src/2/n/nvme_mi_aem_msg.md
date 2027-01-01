---
title: "nvme_mi_aem_msg(2)"
name: "nvme_mi_aem_msg"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_aem_msg/"
description: "struct nvme_mi_aem_msg – AEM Message definition."
---

<p>struct nvme_mi_aem_msg – AEM Message definition.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_aem_msg {
struct nvme_mi_msg_hdr hdr;
struct nvme_mi_aem_occ_list_hdr occ_list_hdr;
};</code></pre><h2>Members</h2>
<dl> 
<dt>hdr</dt> 
<dd>the general response message header</dd> 
<dt>occ_list_hdr</dt> 
<dd>ae occurrence list header.</dd>
</dl> <h2>Description</h2>
<p>Every ae message will start with one of these. The occ_list_hder wil define information about how many ae occ data entries are included. Each entry is defined by the nvme_mi_aem_occ_data structure which will follow the occ_list_hdr. Each nvme_mi_aem_occ_data structure has a fixed length header but a variable length payload ude to occurrence specific and vendor specific info. For this reason, do not index the nvme_mi_ae_occ data structures by array or fixed offset.</p>
