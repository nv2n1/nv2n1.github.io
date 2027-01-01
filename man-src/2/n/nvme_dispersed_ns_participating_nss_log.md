---
title: "nvme_dispersed_ns_participating_nss_log(2)"
name: "nvme_dispersed_ns_participating_nss_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dispersed_ns_participating_nss_log/"
description: "struct nvme_dispersed_ns_participating_nss_log – Dispersed Namespace Participating NVM Subsystems Log"
---

<p>struct nvme_dispersed_ns_participating_nss_log – Dispersed Namespace Participating NVM Subsystems Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_dispersed_ns_participating_nss_log {
__le64 genctr;
__le64 numpsub;
__u8 rsvd16[240];
__u8 participating_nss[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>genctr</dt> 
<dd>Generation Counter</dd> 
<dt>numpsub</dt> 
<dd>Number of Participating NVM Subsystems</dd> 
<dt>rsvd16</dt> 
<dd>Reserved</dd> 
<dt>participating_nss</dt> 
<dd>Participating NVM Subsystem Entry</dd>
</dl>
