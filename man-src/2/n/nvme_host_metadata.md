---
title: "nvme_host_metadata(2)"
name: "nvme_host_metadata"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_metadata/"
description: "struct nvme_host_metadata – Host Metadata Data Structure"
---

<p>struct nvme_host_metadata – Host Metadata Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_host_metadata {
__u8 ndesc;
__u8 rsvd1;
union {
struct nvme_metadata_element_desc descs[0];
__u8 descs_buf[4094];
};
};</code></pre><h2>Members</h2>
<dl> 
<dt>ndesc</dt> 
<dd>Number of metadata element descriptors</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>descs</dt> 
<dd>Metadata element descriptors</dd> 
<dt>descs_buf</dt> 
<dd>Metadata element descriptor buffer</dd>
</dl>
