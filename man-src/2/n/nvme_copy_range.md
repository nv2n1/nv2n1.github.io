---
title: "nvme_copy_range(2)"
name: "nvme_copy_range"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_copy_range/"
description: "struct nvme_copy_range – Copy – Source Range Entries Descriptor Format"
---

<p>struct nvme_copy_range – Copy - Source Range Entries Descriptor Format</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_copy_range {
__u8 rsvd0[8];
__le64 slba;
__le16 nlb;
__u8 rsvd18[6];
__le32 eilbrt;
__le16 elbat;
__le16 elbatm;
};</code></pre><h2>Members</h2>
<dl> 
<dt>rsvd0</dt> 
<dd>Reserved</dd> 
<dt>slba</dt> 
<dd>Starting LBA</dd> 
<dt>nlb</dt> 
<dd>Number of Logical Blocks</dd> 
<dt>rsvd18</dt> 
<dd>Reserved</dd> 
<dt>eilbrt</dt> 
<dd>Expected Initial Logical Block Reference Tag / Expected Logical Block Storage Tag</dd> 
<dt>elbat</dt> 
<dd>Expected Logical Block Application Tag</dd> 
<dt>elbatm</dt> 
<dd>Expected Logical Block Application Tag Mask</dd>
</dl>
