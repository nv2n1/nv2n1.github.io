---
title: "nvme_mi_read_nvm_ss_info(2)"
name: "nvme_mi_read_nvm_ss_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_read_nvm_ss_info/"
description: "struct nvme_mi_read_nvm_ss_info – NVM Subsystem Information Data Structure"
---

<p>struct nvme_mi_read_nvm_ss_info – NVM Subsystem Information Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_read_nvm_ss_info {
__u8 nump;
__u8 mjr;
__u8 mnr;
__u8 rsvd3[29];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nump</dt> 
<dd>Number of Ports</dd> 
<dt>mjr</dt> 
<dd>NVMe-MI Major Version Number</dd> 
<dt>mnr</dt> 
<dd>NVMe-MI Minor Version Number</dd> 
<dt>rsvd3</dt> 
<dd>Reserved</dd>
</dl>
