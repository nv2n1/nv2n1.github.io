---
title: "nvme_id_domain_attr(2)"
name: "nvme_id_domain_attr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_domain_attr/"
description: "struct nvme_id_domain_attr – Domain Attributes Entry"
---

<p>struct nvme_id_domain_attr – Domain Attributes Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_domain_attr {
__le16 dom_id;
__u8 rsvd2[14];
__u8 dom_cap[16];
__u8 unalloc_dom_cap[16];
__u8 max_egrp_dom_cap[16];
__u8 rsvd64[64];
};</code></pre><h2>Members</h2>
<dl> 
<dt>dom_id</dt> 
<dd>Domain Identifier</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>dom_cap</dt> 
<dd>Total Domain Capacity</dd> 
<dt>unalloc_dom_cap</dt> 
<dd>Unallocated Domain Capacity</dd> 
<dt>max_egrp_dom_cap</dt> 
<dd>Max Endurance Group Domain Capacity</dd> 
<dt>rsvd64</dt> 
<dd>Reserved</dd>
</dl>
