---
title: "nvme_lba_status_log(2)"
name: "nvme_lba_status_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_status_log/"
description: "struct nvme_lba_status_log – LBA Status Information Log"
---

<p>struct nvme_lba_status_log – LBA Status Information Log</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lba_status_log {
__le32 lslplen;
__le32 nlslne;
__le32 estulb;
__u8 rsvd12[2];
__le16 lsgc;
struct nvme_lbas_ns_element elements[];
};</code></pre><h2>Members</h2>
<dl> 
<dt>lslplen</dt> 
<dd>LBA Status Log Page Length</dd> 
<dt>nlslne</dt> 
<dd>Number of LBA Status Log Namespace Elements</dd> 
<dt>estulb</dt> 
<dd>Estimate of Unrecoverable Logical Blocks</dd> 
<dt>rsvd12</dt> 
<dd>Reserved</dd> 
<dt>lsgc</dt> 
<dd>LBA Status Generation Counter</dd> 
<dt>elements</dt> 
<dd>LBA Status Log Namespace Element List</dd>
</dl>
