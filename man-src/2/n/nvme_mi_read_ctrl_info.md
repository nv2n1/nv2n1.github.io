---
title: "nvme_mi_read_ctrl_info(2)"
name: "nvme_mi_read_ctrl_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_read_ctrl_info/"
description: "struct nvme_mi_read_ctrl_info – Controller Information Data Structure"
---

<p>struct nvme_mi_read_ctrl_info – Controller Information Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_read_ctrl_info {
__u8 portid;
__u8 rsvd1[4];
__u8 prii;
__le16 pri;
__le16 vid;
__le16 did;
__le16 ssvid;
__le16 ssid;
__u8 rsvd16[16];
};</code></pre><h2>Members</h2>
<dl> 
<dt>portid</dt> 
<dd>Port Identifier</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>prii</dt> 
<dd>PCIe Routing ID Information</dd> 
<dt>pri</dt> 
<dd>PCIe Routing ID</dd> 
<dt>vid</dt> 
<dd>PCI Vendor ID</dd> 
<dt>did</dt> 
<dd>PCI Device ID</dd> 
<dt>ssvid</dt> 
<dd>PCI Subsystem Vendor ID</dd> 
<dt>ssid</dt> 
<dd>PCI Subsystem Device ID</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd>
</dl>
