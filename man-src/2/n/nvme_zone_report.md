---
title: "nvme_zone_report(2)"
name: "nvme_zone_report"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zone_report/"
description: "struct nvme_zone_report – Report Zones Data Structure"
---

<p>struct nvme_zone_report – Report Zones Data Structure</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zone_report {
__le64 nr_zones;
__u8 rsvd8[56];
struct nvme_zns_desc entries[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nr_zones</dt> 
<dd>Number of descriptors in <i>entries</i></dd> 
<dt>rsvd8</dt> 
<dd>Reserved</dd> 
<dt>entries</dt> 
<dd>Zoned namespace descriptors</dd>
</dl>
