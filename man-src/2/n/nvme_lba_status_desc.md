---
title: "nvme_lba_status_desc(2)"
name: "nvme_lba_status_desc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_status_desc/"
description: "struct nvme_lba_status_desc – LBA Status Descriptor Entry"
---

<p>struct nvme_lba_status_desc – LBA Status Descriptor Entry</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lba_status_desc {
__le64 dslba;
__le32 nlb;
__u8 rsvd12;
__u8 status;
__u8 rsvd14[2];
};</code></pre><h2>Members</h2>
<dl> 
<dt>dslba</dt> 
<dd>Descriptor Starting LBA</dd> 
<dt>nlb</dt> 
<dd>Number of Logical Blocks</dd> 
<dt>rsvd12</dt> 
<dd>Reserved</dd> 
<dt>status</dt> 
<dd>Additional status about this LBA range</dd> 
<dt>rsvd14</dt> 
<dd>Reserved</dd>
</dl>
