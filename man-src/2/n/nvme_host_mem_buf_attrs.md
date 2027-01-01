---
title: "nvme_host_mem_buf_attrs(2)"
name: "nvme_host_mem_buf_attrs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_mem_buf_attrs/"
description: "struct nvme_host_mem_buf_attrs – Host Memory Buffer – Attributes Data Structure"
---

<p>struct nvme_host_mem_buf_attrs – Host Memory Buffer - Attributes Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_host_mem_buf_attrs {
__le32 hsize;
__le32 hmdlal;
__le32 hmdlau;
__le32 hmdlec;
__u8 rsvd16[4080];
};</code></pre><h2>Members</h2>
<dl> 
<dt>hsize</dt> 
<dd>Host Memory Buffer Size</dd> 
<dt>hmdlal</dt> 
<dd>Host Memory Descriptor List Lower Address</dd> 
<dt>hmdlau</dt> 
<dd>Host Memory Descriptor List Upper Address</dd> 
<dt>hmdlec</dt> 
<dd>Host Memory Descriptor List Entry Count</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd>
</dl>
