---
title: "nvme_copy_range_f1(2)"
name: "nvme_copy_range_f1"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_copy_range_f1/"
description: "struct nvme_copy_range_f1 – Copy – Source Range Entries Descriptor Format 1h"
---

<p>struct nvme_copy_range_f1 – Copy - Source Range Entries Descriptor Format 1h</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_copy_range_f1 {
__u8 rsvd0[8];
__le64 slba;
__le16 nlb;
__u8 rsvd18[8];
__u8 elbt[10];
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
<dt>elbt</dt> 
<dd>Expected Initial Logical Block Reference Tag / Expected Logical Block Storage Tag</dd> 
<dt>elbat</dt> 
<dd>Expected Logical Block Application Tag</dd> 
<dt>elbatm</dt> 
<dd>Expected Logical Block Application Tag Mask</dd>
</dl>
