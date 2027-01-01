---
title: "nvme_capacity_config_desc(2)"
name: "nvme_capacity_config_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_capacity_config_desc/"
description: "struct nvme_capacity_config_desc – Capacity Configuration structure definitions"
---

<p>struct nvme_capacity_config_desc – Capacity Configuration structure definitions</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_capacity_config_desc {
__le16 cap_config_id;
__le16 domainid;
__le16 egcn;
__u8 rsvd6[26];
struct nvme_end_grp_config_desc egcd[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>cap_config_id</dt> 
<dd>Capacity Configuration Identifier</dd> 
<dt>domainid</dt> 
<dd>Domain Identifier</dd> 
<dt>egcn</dt> 
<dd>Number Endurance Group Configuration Descriptors</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd> 
<dt>egcd</dt> 
<dd>Endurance Group Config descriptors. See <i>struct</i> nvme_end_grp_config_desc</dd>
</dl>
