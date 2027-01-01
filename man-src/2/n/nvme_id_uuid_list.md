---
title: "nvme_id_uuid_list(2)"
name: "nvme_id_uuid_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_uuid_list/"
description: "struct nvme_id_uuid_list – UUID list"
---

<p>struct nvme_id_uuid_list – UUID list</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_uuid_list {
__u8 rsvd0[32];
struct nvme_id_uuid_list_entry entry[NVME_ID_UUID_LIST_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rsvd0</dt> 
<dd>reserved</dd> 
<dt>entry</dt> 
<dd>UUID list entry</dd>
</dl>
