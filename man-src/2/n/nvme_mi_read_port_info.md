---
title: "nvme_mi_read_port_info(2)"
name: "nvme_mi_read_port_info"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_read_port_info/"
description: "struct nvme_mi_read_port_info – Port Information Data Structure"
---

<p>struct nvme_mi_read_port_info – Port Information Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_read_port_info {
__u8 portt;
__u8 rsvd1;
__le16 mmctptus;
__le32 meb;
union {
struct nvme_mi_port_pcie pcie;
struct nvme_mi_port_smb smb;
};
};</code></pre><h2>Members</h2>
<dl> 
<dt>portt</dt> 
<dd>Port Type</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>mmctptus</dt> 
<dd>Maximum MCTP Transmission Unit Size</dd> 
<dt>meb</dt> 
<dd>Management Endpoint Buffer Size</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>pcie</dt> 
<dd>PCIe Port Specific Data</dd> 
<dt>smb</dt> 
<dd>SMBus Port Specific Data</dd>
</dl>
