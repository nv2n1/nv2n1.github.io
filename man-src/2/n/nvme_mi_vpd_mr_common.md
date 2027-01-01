---
title: "nvme_mi_vpd_mr_common(2)"
name: "nvme_mi_vpd_mr_common"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_vpd_mr_common/"
description: "struct nvme_mi_vpd_mr_common – NVMe MultiRecord Area"
---

<p>struct nvme_mi_vpd_mr_common – NVMe MultiRecord Area</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_vpd_mr_common {
__u8 type;
__u8 rf;
__u8 rlen;
__u8 rchksum;
__u8 hchksum;
union {
struct nvme_mi_vpd_mra nmra;
struct nvme_mi_vpd_ppmra ppmra;
struct nvme_mi_vpd_tra tmra;
};
};</code></pre><h2>Members</h2>
<dl> 
<dt>type</dt> 
<dd>NVMe Record Type ID</dd> 
<dt>rf</dt> 
<dd>Record Format</dd> 
<dt>rlen</dt> 
<dd>Record Length</dd> 
<dt>rchksum</dt> 
<dd>Record Checksum</dd> 
<dt>hchksum</dt> 
<dd>Header Checksum</dd> 
<dt>{unnamed_union}</dt> 
<dd>anonymous</dd> 
<dt>nmra</dt> 
<dd>NVMe MultiRecord Area</dd> 
<dt>ppmra</dt> 
<dd>NVMe PCIe Port MultiRecord Area</dd> 
<dt>tmra</dt> 
<dd>Topology MultiRecord Area</dd>
</dl>
