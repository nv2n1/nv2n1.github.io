---
title: "nvme_mi_vpd_ppmra(2)"
name: "nvme_mi_vpd_ppmra"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_vpd_ppmra/"
description: "struct nvme_mi_vpd_ppmra – NVMe PCIe Port MultiRecord Area"
---

<p>struct nvme_mi_vpd_ppmra – NVMe PCIe Port MultiRecord Area</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_vpd_ppmra {
__u8 nppmravn;
__u8 pn;
__u8 ppi;
__u8 ls;
__u8 mlw;
__u8 mctp;
__u8 refccap;
__u8 pi;
__u8 rsvd13[3];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nppmravn</dt> 
<dd>NVMe PCIe Port MultiRecord Area Version Number</dd> 
<dt>pn</dt> 
<dd>PCIe Port Number</dd> 
<dt>ppi</dt> 
<dd>Port Information</dd> 
<dt>ls</dt> 
<dd>PCIe Link Speed</dd> 
<dt>mlw</dt> 
<dd>PCIe Maximum Link Width</dd> 
<dt>mctp</dt> 
<dd>MCTP Support</dd> 
<dt>refccap</dt> 
<dd>Ref Clk Capability</dd> 
<dt>pi</dt> 
<dd>Port Identifier</dd> 
<dt>rsvd13</dt> 
<dd>Reserved</dd>
</dl>
