---
title: "nvme_metadata_element_desc(2)"
name: "nvme_metadata_element_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_metadata_element_desc/"
description: "struct nvme_metadata_element_desc – Metadata Element Descriptor"
---

<p>struct nvme_metadata_element_desc – Metadata Element Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_metadata_element_desc {
__u8 type;
__u8 rev;
__le16 len;
__u8 val[0];
};</code></pre><h2>Members</h2>
<dl> 
<dt>type</dt> 
<dd>Element Type (ET)</dd> 
<dt>rev</dt> 
<dd>Element Revision (ER)</dd> 
<dt>len</dt> 
<dd>Element Length (ELEN)</dd> 
<dt>val</dt> 
<dd>Element Value (EVAL), UTF-8 string</dd>
</dl>
