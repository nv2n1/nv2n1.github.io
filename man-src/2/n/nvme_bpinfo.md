---
title: "nvme_bpinfo(2)"
name: "nvme_bpinfo"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_bpinfo/"
description: "enum nvme_bpinfo – This field indicates the boot partition information"
---

<p>enum nvme_bpinfo – This field indicates the boot partition information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_bpinfo { NVME_BPINFO_BPSZ_SHIFT , NVME_BPINFO_BRS_SHIFT , NVME_BPINFO_ABPID_SHIFT , NVME_BPINFO_BPSZ_MASK , NVME_BPINFO_BRS_MASK , NVME_BPINFO_ABPID_MASK , NVME_BPINFO_BRS_NONE , NVME_BPINFO_BRS_READ_IN_PROGRESS , NVME_BPINFO_BRS_READ_SUCCESS , NVME_BPINFO_BRS_READ_ERROR</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_BPINFO_BPSZ_SHIFT</dt> 
<dd>Shift amount to get the boot partition size</dd> 
<dt>NVME_BPINFO_BRS_SHIFT</dt> 
<dd>Shift amount to get the boot read status</dd> 
<dt>NVME_BPINFO_ABPID_SHIFT</dt> 
<dd>Shift amount to get the active boot partition ID</dd> 
<dt>NVME_BPINFO_BPSZ_MASK</dt> 
<dd>Mask to get the boot partition size</dd> 
<dt>NVME_BPINFO_BRS_MASK</dt> 
<dd>Mask to get the boot read status</dd> 
<dt>NVME_BPINFO_ABPID_MASK</dt> 
<dd>Mask to get the active boot partition ID</dd> 
<dt>NVME_BPINFO_BRS_NONE</dt> 
<dd>No boot partition read operation requested</dd> 
<dt>NVME_BPINFO_BRS_READ_IN_PROGRESS</dt> 
<dd>Boot partition read in progress</dd> 
<dt>NVME_BPINFO_BRS_READ_SUCCESS</dt> 
<dd>Boot partition read completed successfully</dd> 
<dt>NVME_BPINFO_BRS_READ_ERROR</dt> 
<dd>Error completing boot partition read</dd>
</dl>
