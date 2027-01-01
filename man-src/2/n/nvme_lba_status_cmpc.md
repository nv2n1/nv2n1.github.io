---
title: "nvme_lba_status_cmpc(2)"
name: "nvme_lba_status_cmpc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lba_status_cmpc/"
description: "enum nvme_lba_status_cmpc – Get LBA Status Command Completion Condition"
---

<p>enum nvme_lba_status_cmpc – Get LBA Status Command Completion Condition</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lba_status_cmpc { NVME_LBA_STATUS_CMPC_NO_CMPC , NVME_LBA_STATUS_CMPC_INCOMPLETE , NVME_LBA_STATUS_CMPC_COMPLETE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LBA_STATUS_CMPC_NO_CMPC</dt> 
<dd>No indication of the completion condition</dd> 
<dt>NVME_LBA_STATUS_CMPC_INCOMPLETE</dt> 
<dd>Command completed, but additional LBA Status Descriptor Entries are available to transfer or scan did not complete (if ATYPE = 10h)</dd> 
<dt>NVME_LBA_STATUS_CMPC_COMPLETE</dt> 
<dd>Completed the specified action over the number of LBAs specified in the Range Length field and transferred all available LBA Status Descriptors</dd>
</dl>
