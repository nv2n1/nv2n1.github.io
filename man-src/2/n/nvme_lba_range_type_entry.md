---
title: "nvme_lba_range_type_entry(2)"
name: "nvme_lba_range_type_entry"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_range_type_entry/"
description: "struct nvme_lba_range_type_entry – LBA Range Type – Data Structure Entry"
---

<p>struct nvme_lba_range_type_entry – LBA Range Type - Data Structure Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lba_range_type_entry {
__u8 type;
__u8 attributes;
__u8 rsvd2[14];
__le64 slba;
__le64 nlb;
__u8 guid[16];
__u8 rsvd48[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>type</dt> 
<dd>Specifies the Type of the LBA range</dd> 
<dt>attributes</dt> 
<dd>Specifies attributes of the LBA range</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>slba</dt> 
<dd>Starting LBA</dd> 
<dt>nlb</dt> 
<dd>Number of Logical Blocks</dd> 
<dt>guid</dt> 
<dd>Unique Identifier</dd> 
<dt>rsvd48</dt> 
<dd>Reserved</dd>
</dl>
