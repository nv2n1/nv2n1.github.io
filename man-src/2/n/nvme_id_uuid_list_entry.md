---
title: "nvme_id_uuid_list_entry(2)"
name: "nvme_id_uuid_list_entry"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_uuid_list_entry/"
description: "struct nvme_id_uuid_list_entry – UUID List Entry"
---

<p>struct nvme_id_uuid_list_entry – UUID List Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_uuid_list_entry {
__u8 header;
__u8 rsvd1[15];
__u8 uuid[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>header</dt> 
<dd>UUID Lists Entry Header</dd> 
<dt>rsvd1</dt> 
<dd>reserved</dd> 
<dt>uuid</dt> 
<dd>128-bit Universally Unique Identifier</dd>
</dl>
