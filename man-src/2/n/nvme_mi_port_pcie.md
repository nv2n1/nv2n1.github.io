---
title: "nvme_mi_port_pcie(2)"
name: "nvme_mi_port_pcie"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_port_pcie/"
description: "struct nvme_mi_port_pcie – PCIe Port Specific Data"
---

<p>struct nvme_mi_port_pcie – PCIe Port Specific Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_port_pcie {
__u8 mps;
__u8 sls;
__u8 cls;
__u8 mlw;
__u8 nlw;
__u8 pn;
__u8 rsvd14[18];
};</code></pre><h2>Members</h2>
<dl> 
<dt>mps</dt> 
<dd>PCIe Maximum Payload Size</dd> 
<dt>sls</dt> 
<dd>PCIe Supported Link Speeds Vector</dd> 
<dt>cls</dt> 
<dd>PCIe Current Link Speed</dd> 
<dt>mlw</dt> 
<dd>PCIe Maximum Link Width</dd> 
<dt>nlw</dt> 
<dd>PCIe Negotiated Link Width</dd> 
<dt>pn</dt> 
<dd>PCIe Port Number</dd> 
<dt>rsvd14</dt> 
<dd>Reserved</dd>
</dl>
