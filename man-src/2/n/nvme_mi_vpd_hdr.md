---
title: "nvme_mi_vpd_hdr(2)"
name: "nvme_mi_vpd_hdr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_vpd_hdr/"
description: "struct nvme_mi_vpd_hdr – Vital Product Data Common Header"
---

<p>struct nvme_mi_vpd_hdr – Vital Product Data Common Header</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_mi_vpd_hdr {
__u8 ipmiver;
__u8 iuaoff;
__u8 ciaoff;
__u8 biaoff;
__u8 piaoff;
__u8 mrioff;
__u8 rsvd6;
__u8 chchk;
__u8 vpd[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ipmiver</dt> 
<dd>IPMI Format Version Number</dd> 
<dt>iuaoff</dt> 
<dd>Internal Use Area Starting Offset</dd> 
<dt>ciaoff</dt> 
<dd>Chassis Info Area Starting Offset</dd> 
<dt>biaoff</dt> 
<dd>Board Info Area Starting Offset</dd> 
<dt>piaoff</dt> 
<dd>Product Info Area Starting Offset</dd> 
<dt>mrioff</dt> 
<dd>MultiRecord Info Area Starting Offset</dd> 
<dt>rsvd6</dt> 
<dd>Reserved</dd> 
<dt>chchk</dt> 
<dd>Common Header Checksum</dd> 
<dt>vpd</dt> 
<dd>Vital Product Data</dd>
</dl>
