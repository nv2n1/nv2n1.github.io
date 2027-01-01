---
title: "nvme_mi_nvm_ss_health_status(2)"
name: "nvme_mi_nvm_ss_health_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_nvm_ss_health_status/"
description: "struct nvme_mi_nvm_ss_health_status – Subsystem Management Data Structure"
---

<p>struct nvme_mi_nvm_ss_health_status – Subsystem Management Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_nvm_ss_health_status {
__u8 nss;
__u8 sw;
__u8 ctemp;
__u8 pdlu;
__le16 ccs;
__u8 rsvd8[2];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nss</dt> 
<dd>NVM Subsystem Status</dd> 
<dt>sw</dt> 
<dd>Smart Warnings</dd> 
<dt>ctemp</dt> 
<dd>Composite Temperature</dd> 
<dt>pdlu</dt> 
<dd>Percentage Drive Life Used</dd> 
<dt>ccs</dt> 
<dd>Composite Controller Status</dd> 
<dt>rsvd8</dt> 
<dd>Reserved</dd>
</dl>
