---
title: "nvme_id_nvmset_list(2)"
name: "nvme_id_nvmset_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_nvmset_list/"
description: "struct nvme_id_nvmset_list – NVM set list"
---

<p>struct nvme_id_nvmset_list – NVM set list</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_nvmset_list {
__u8 nid;
__u8 rsvd1[127];
struct nvme_nvmset_attr ent[NVME_ID_NVMSET_LIST_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nid</dt> 
<dd>Nvmset id</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>ent</dt> 
<dd>nvmset id list</dd>
</dl>
