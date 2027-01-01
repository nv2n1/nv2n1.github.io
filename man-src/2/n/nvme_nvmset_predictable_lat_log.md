---
title: "nvme_nvmset_predictable_lat_log(2)"
name: "nvme_nvmset_predictable_lat_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvmset_predictable_lat_log/"
description: "struct nvme_nvmset_predictable_lat_log – Predictable Latency Mode – Deterministic Threshold Configuration Data"
---

<p>struct nvme_nvmset_predictable_lat_log – Predictable Latency Mode - Deterministic Threshold Configuration Data</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_nvmset_predictable_lat_log {
__u8 status;
__u8 rsvd1;
__le16 event_type;
__u8 rsvd4[28];
__le64 dtwin_rt;
__le64 dtwin_wt;
__le64 dtwin_tmax;
__le64 ndwin_tmin_hi;
__le64 ndwin_tmin_lo;
__u8 rsvd72[56];
__le64 dtwin_re;
__le64 dtwin_we;
__le64 dtwin_te;
__u8 rsvd152[360];
};</code></pre><h2>Members</h2>
<dl> 
<dt>status</dt> 
<dd>Status</dd> 
<dt>rsvd1</dt> 
<dd>Reserved</dd> 
<dt>event_type</dt> 
<dd>Event Type</dd> 
<dt>rsvd4</dt> 
<dd>Reserved</dd> 
<dt>dtwin_rt</dt> 
<dd>DTWIN Reads Typical</dd> 
<dt>dtwin_wt</dt> 
<dd>DTWIN Writes Typical</dd> 
<dt>dtwin_tmax</dt> 
<dd>DTWIN Time Maximum</dd> 
<dt>ndwin_tmin_hi</dt> 
<dd>NDWIN Time Minimum High</dd> 
<dt>ndwin_tmin_lo</dt> 
<dd>NDWIN Time Minimum Low</dd> 
<dt>rsvd72</dt> 
<dd>Reserved</dd> 
<dt>dtwin_re</dt> 
<dd>DTWIN Reads Estimate</dd> 
<dt>dtwin_we</dt> 
<dd>DTWIN Writes Estimate</dd> 
<dt>dtwin_te</dt> 
<dd>DTWIN Time Estimate</dd> 
<dt>rsvd152</dt> 
<dd>Reserved</dd>
</dl>
