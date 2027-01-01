---
title: "nvme_plm_config(2)"
name: "nvme_plm_config"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_plm_config/"
description: "struct nvme_plm_config – Predictable Latency Mode – Deterministic Threshold Configuration Data Structure"
---

<p>struct nvme_plm_config – Predictable Latency Mode - Deterministic Threshold Configuration Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_plm_config {
__le16 ee;
__u8 rsvd2[30];
__le64 dtwinrt;
__le64 dtwinwt;
__le64 dtwintt;
__u8 rsvd56[456];
};</code></pre><h2>Members</h2>
<dl> 
<dt>ee</dt> 
<dd>Enable Event</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>dtwinrt</dt> 
<dd>DTWIN Reads Threshold</dd> 
<dt>dtwinwt</dt> 
<dd>DTWIN Writes Threshold</dd> 
<dt>dtwintt</dt> 
<dd>DTWIN Time Threshold</dd> 
<dt>rsvd56</dt> 
<dd>Reserved</dd>
</dl>
