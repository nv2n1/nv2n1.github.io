---
title: "nvme_boot_partition(2)"
name: "nvme_boot_partition"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_boot_partition/"
description: "struct nvme_boot_partition – Boot Partition Log"
---

<p>struct nvme_boot_partition – Boot Partition Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_boot_partition {
__u8 lid;
__u8 rsvd1[3];
__le32 bpinfo;
__u8 rsvd8[8];
__u8 boot_partition_data[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lid</dt> 
<dd>Boot Partition Identifier</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>bpinfo</dt> 
<dd>Boot Partition Information</dd> 
<dt>rsvd8</dt> 
<dd>Reserved</dd> 
<dt>boot_partition_data</dt> 
<dd>Contains the contents of the specified Boot Partition</dd>
</dl>
