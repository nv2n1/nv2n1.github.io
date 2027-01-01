---
title: "nvme_feat_fdp_events_cdw11(2)"
name: "nvme_feat_fdp_events_cdw11"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_feat_fdp_events_cdw11/"
description: "struct nvme_feat_fdp_events_cdw11 – FDP Events Feature Command Dword 11 Deprecated: doesn't support this struct. Use NVME_FEAT_FDPE_*** definitions instead."
---

<p>struct nvme_feat_fdp_events_cdw11 – FDP Events Feature Command Dword 11 Deprecated: doesn't support this struct. Use NVME_FEAT_FDPE_*** definitions instead.</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_feat_fdp_events_cdw11 {
__le16 phndl;
__u8 noet;
__u8 rsvd24;
};</code></pre><h2>Members</h2>
<dl> 
<dt>phndl</dt> 
<dd>Placement Handle</dd> 
<dt>noet</dt> 
<dd>Number of FDP Event Types</dd> 
<dt>rsvd24</dt> 
<dd>Reserved</dd>
</dl>
