---
title: "nvme_mi_port_smb(2)"
name: "nvme_mi_port_smb"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_port_smb/"
description: "struct nvme_mi_port_smb – SMBus Port Specific Data"
---

<p>struct nvme_mi_port_smb – SMBus Port Specific Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_port_smb {
__u8 vpd_addr;
__u8 mvpd_freq;
__u8 mme_addr;
__u8 mme_freq;
__u8 nvmebm;
__u8 rsvd13[19];
};</code></pre><h2>Members</h2>
<dl> 
<dt>vpd_addr</dt> 
<dd>Current VPD SMBus/I2C Address</dd> 
<dt>mvpd_freq</dt> 
<dd>Maximum VPD Access SMBus/I2C Frequency</dd> 
<dt>mme_addr</dt> 
<dd>Current Management Endpoint SMBus/I2C Address</dd> 
<dt>mme_freq</dt> 
<dd>Maximum Management Endpoint SMBus/I2C Frequency</dd> 
<dt>nvmebm</dt> 
<dd>NVMe Basic Management</dd> 
<dt>rsvd13</dt> 
<dd>Reserved</dd>
</dl>
