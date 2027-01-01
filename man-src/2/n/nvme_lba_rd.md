---
title: "nvme_lba_rd(2)"
name: "nvme_lba_rd"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_rd/"
description: "struct nvme_lba_rd – LBA Range Descriptor"
---

<p>struct nvme_lba_rd – LBA Range Descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lba_rd {
__le64 rslba;
__le32 rnlb;
__u8 rsvd12[4];
};</code></pre><h2>Members</h2>
<dl> 
<dt>rslba</dt> 
<dd>Range Starting LBA</dd> 
<dt>rnlb</dt> 
<dd>Range Number of Logical Blocks</dd> 
<dt>rsvd12</dt> 
<dd>Reserved</dd>
</dl>
