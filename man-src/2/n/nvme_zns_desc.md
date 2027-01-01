---
title: "nvme_zns_desc(2)"
name: "nvme_zns_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_desc/"
description: "struct nvme_zns_desc – Zone Descriptor Data Structure"
---

<p>struct nvme_zns_desc – Zone Descriptor Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_desc {
__u8 zt;
__u8 zs;
__u8 za;
__u8 zai;
__u8 rsvd4[4];
__le64 zcap;
__le64 zslba;
__le64 wp;
__u8 rsvd32[32];
};</code></pre><h2>Members</h2>
<dl> 
<dt>zt</dt> 
<dd>Zone Type</dd> 
<dt>zs</dt> 
<dd>Zone State</dd> 
<dt>za</dt> 
<dd>Zone Attributes</dd> 
<dt>zai</dt> 
<dd>Zone Attributes Information</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>zcap</dt> 
<dd>Zone Capacity</dd> 
<dt>zslba</dt> 
<dd>Zone Start Logical Block Address</dd> 
<dt>wp</dt> 
<dd>Write Pointer</dd> 
<dt>rsvd32</dt> 
<dd>Reserved</dd>
</dl>
