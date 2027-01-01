---
title: "nvme_lba_status_atype(2)"
name: "nvme_lba_status_atype"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_status_atype/"
description: "enum nvme_lba_status_atype – Action type the controller uses to return LBA status"
---

<p>enum nvme_lba_status_atype – Action type the controller uses to return LBA status</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lba_status_atype { NVME_LBA_STATUS_ATYPE_ALLOCATED , NVME_LBA_STATUS_ATYPE_SCAN_UNTRACKED , NVME_LBA_STATUS_ATYPE_TRACKED</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LBA_STATUS_ATYPE_ALLOCATED</dt> 
<dd>Return tracked allocated LBAs status</dd> 
<dt>NVME_LBA_STATUS_ATYPE_SCAN_UNTRACKED</dt> 
<dd>Perform scan and return Untracked and Tracked Potentially Unrecoverable LBAs status</dd> 
<dt>NVME_LBA_STATUS_ATYPE_TRACKED</dt> 
<dd>Return Tracked Potentially Unrecoverable LBAs associated with physical storage</dd>
</dl>
