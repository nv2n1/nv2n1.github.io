---
title: "nvme_id_ns_granularity_list(2)"
name: "nvme_id_ns_granularity_list"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ns_granularity_list/"
description: "struct nvme_id_ns_granularity_list – Namespace Granularity List"
---

<p>struct nvme_id_ns_granularity_list – Namespace Granularity List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_id_ns_granularity_list {
__le32 attributes;
__u8 num_descriptors;
__u8 rsvd5[27];
struct nvme_id_ns_granularity_desc entry[NVME_ID_ND_DESCRIPTOR_MAX];
__u8 rsvd288[3808];
};</code></pre><h2>Members</h2>
<dl> 
<dt>attributes</dt> 
<dd>Namespace Granularity Attributes</dd> 
<dt>num_descriptors</dt> 
<dd>Number of Descriptors</dd> 
<dt>rsvd5</dt> 
<dd>reserved</dd> 
<dt>entry</dt> 
<dd>Namespace Granularity Descriptor</dd> 
<dt>rsvd288</dt> 
<dd>reserved</dd>
</dl>
