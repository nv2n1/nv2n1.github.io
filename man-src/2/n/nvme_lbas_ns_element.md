---
title: "nvme_lbas_ns_element(2)"
name: "nvme_lbas_ns_element"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lbas_ns_element/"
description: "struct nvme_lbas_ns_element – LBA Status Log Namespace Element"
---

<p>struct nvme_lbas_ns_element – LBA Status Log Namespace Element</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lbas_ns_element {
__le32 neid;
__le32 nlrd;
__u8 ratype;
__u8 rsvd8[7];
struct nvme_lba_rd lba_rd[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>neid</dt> 
<dd>Namespace Element Identifier</dd> 
<dt>nlrd</dt> 
<dd>Number of LBA Range Descriptors</dd> 
<dt>ratype</dt> 
<dd>Recommended Action Type. see <i>enum</i> nvme_lba_status_atype</dd> 
<dt>rsvd8</dt> 
<dd>Reserved</dd> 
<dt>lba_rd</dt> 
<dd>LBA Range Descriptor</dd>
</dl>
