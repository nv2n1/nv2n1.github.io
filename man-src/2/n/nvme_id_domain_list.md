---
title: "nvme_id_domain_list(2)"
name: "nvme_id_domain_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_domain_list/"
description: "struct nvme_id_domain_list – Domain List"
---

<p>struct nvme_id_domain_list – Domain List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_domain_list {
__u8 num;
__u8 rsvd[127];
struct nvme_id_domain_attr domain_attr[NVME_ID_DOMAIN_LIST_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>num</dt> 
<dd>Number of domain attributes</dd> 
<dt>rsvd</dt> 
<dd>Reserved</dd> 
<dt>domain_attr</dt> 
<dd>List of domain attributes</dd>
</dl>
