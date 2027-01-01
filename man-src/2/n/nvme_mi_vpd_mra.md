---
title: "nvme_mi_vpd_mra(2)"
name: "nvme_mi_vpd_mra"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_vpd_mra/"
description: "struct nvme_mi_vpd_mra – NVMe MultiRecord Area"
---

<p>struct nvme_mi_vpd_mra – NVMe MultiRecord Area</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_vpd_mra {
__u8 nmravn;
__u8 ff;
__u8 rsvd7[6];
__u8 i18vpwr;
__u8 m18vpwr;
__u8 i33vpwr;
__u8 m33vpwr;
__u8 rsvd17;
__u8 m33vapsr;
__u8 i5vapsr;
__u8 m5vapsr;
__u8 i12vapsr;
__u8 m12vapsr;
__u8 mtl;
__u8 tnvmcap[16];
__u8 rsvd37[27];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nmravn</dt> 
<dd>NVMe MultiRecord Area Version Number</dd> 
<dt>ff</dt> 
<dd>Form Factor</dd> 
<dt>rsvd7</dt> 
<dd>Reserved</dd> 
<dt>i18vpwr</dt> 
<dd>Initial 1.8 V Power Supply Requirements</dd> 
<dt>m18vpwr</dt> 
<dd>Maximum 1.8 V Power Supply Requirements</dd> 
<dt>i33vpwr</dt> 
<dd>Initial 3.3 V Power Supply Requirements</dd> 
<dt>m33vpwr</dt> 
<dd>Maximum 3.3 V Power Supply Requirements</dd> 
<dt>rsvd17</dt> 
<dd>Reserved</dd> 
<dt>m33vapsr</dt> 
<dd>Maximum 3.3 Vi aux Power Supply Requirements</dd> 
<dt>i5vapsr</dt> 
<dd>Initial 5 V Power Supply Requirements</dd> 
<dt>m5vapsr</dt> 
<dd>Maximum 5 V Power Supply Requirements</dd> 
<dt>i12vapsr</dt> 
<dd>Initial 12 V Power Supply Requirements</dd> 
<dt>m12vapsr</dt> 
<dd>Maximum 12 V Power Supply Requirements</dd> 
<dt>mtl</dt> 
<dd>Maximum Thermal Load</dd> 
<dt>tnvmcap</dt> 
<dd>Total NVM Capacity</dd> 
<dt>rsvd37</dt> 
<dd>Reserved</dd>
</dl>
