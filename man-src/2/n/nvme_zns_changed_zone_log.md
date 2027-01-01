---
title: "nvme_zns_changed_zone_log(2)"
name: "nvme_zns_changed_zone_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_zns_changed_zone_log/"
description: "struct nvme_zns_changed_zone_log – ZNS Changed Zone List log"
---

<p>struct nvme_zns_changed_zone_log – ZNS Changed Zone List log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_zns_changed_zone_log {
__le16 nrzid;
__u8 rsvd2[6];
__le64 zid[NVME_ZNS_CHANGED_ZONES_MAX];
};</code></pre><h2>Members</h2>
<dl> 
<dt>nrzid</dt> 
<dd>Number of Zone Identifiers</dd> 
<dt>rsvd2</dt> 
<dd>Reserved</dd> 
<dt>zid</dt> 
<dd>Zone Identifier</dd>
</dl>
