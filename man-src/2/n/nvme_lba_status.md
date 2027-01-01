---
title: "nvme_lba_status(2)"
name: "nvme_lba_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_status/"
description: "struct nvme_lba_status – LBA Status Descriptor List"
---

<p>struct nvme_lba_status – LBA Status Descriptor List</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lba_status {
__le32 nlsd;
__u8 cmpc;
__u8 rsvd5[3];
struct nvme_lba_status_desc descs[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nlsd</dt> 
<dd>Number of LBA Status Descriptors</dd> 
<dt>cmpc</dt> 
<dd>Completion Condition</dd> 
<dt>rsvd5</dt> 
<dd>Reserved</dd> 
<dt>descs</dt> 
<dd>LBA status descriptor Entry</dd>
</dl>
