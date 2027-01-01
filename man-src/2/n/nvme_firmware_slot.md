---
title: "nvme_firmware_slot(2)"
name: "nvme_firmware_slot"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_firmware_slot/"
description: "struct nvme_firmware_slot – Firmware Slot Information Log"
---

<p>struct nvme_firmware_slot – Firmware Slot Information Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_firmware_slot {
__u8 afi;
__u8 rsvd1[7];
char frs[7][8];
__u8 rsvd2[448];
};</code></pre><h2>Members</h2>
<dl> 
<dt>afi</dt> 
<dd>Active Firmware Info</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>frs</dt> 
<dd>Firmware Revision for Slot</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd>
</dl>
