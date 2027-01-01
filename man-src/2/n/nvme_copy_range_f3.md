---
title: "nvme_copy_range_f3(2)"
name: "nvme_copy_range_f3"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_copy_range_f3/"
description: "struct nvme_copy_range_f3 – Copy – Source Range Entries Descriptor Format 3h"
---

<p>struct nvme_copy_range_f3 – Copy - Source Range Entries Descriptor Format 3h</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_copy_range_f3 {
__le32 snsid;
__u8 rsvd4[4];
__le64 slba;
__le16 nlb;
__u8 rsvd18[4];
__le16 sopt;
__u8 rsvd24[2];
__u8 elbt[10];
__le16 elbat;
__le16 elbatm;
};</code></pre><h2>Members</h2>
<dl> 
<dt>snsid</dt> 
<dd>Source Namespace Identifier</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>slba</dt> 
<dd>Starting LBA</dd> 
<dt>nlb</dt> 
<dd>Number of Logical Blocks</dd> 
<dt>rsvd18</dt> 
<dd>Reserved</dd> 
<dt>sopt</dt> 
<dd>Source Options</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd> 
<dt>elbt</dt> 
<dd>Expected Initial Logical Block Reference Tag / Expected Logical Block Storage Tag</dd> 
<dt>elbat</dt> 
<dd>Expected Logical Block Application Tag</dd> 
<dt>elbatm</dt> 
<dd>Expected Logical Block Application Tag Mask</dd>
</dl>
