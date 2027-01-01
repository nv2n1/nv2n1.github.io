---
title: "nvme_id_iocs_iocsc(2)"
name: "nvme_id_iocs_iocsc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_iocs_iocsc/"
description: "enum nvme_id_iocs_iocsc – This field indicates the Identify I/O Command Set Data Structure"
---

<p>enum nvme_id_iocs_iocsc – This field indicates the Identify I/O Command Set Data Structure</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_iocs_iocsc { NVME_IOCS_IOCSC_NVMCS_SHIFT , NVME_IOCS_IOCSC_NVMCS_MASK , NVME_IOCS_IOCSC_KVCS_SHIFT , NVME_IOCS_IOCSC_KVCS_MASK , NVME_IOCS_IOCSC_ZNSCS_SHIFT , NVME_IOCS_IOCSC_ZNSCS_MASK , NVME_IOCS_IOCSC_SLMCS_SHIFT , NVME_IOCS_IOCSC_SLMCS_MASK , NVME_IOCS_IOCSC_CPNCS_SHIFT , NVME_IOCS_IOCSC_CPNCS_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_IOCS_IOCSC_NVMCS_SHIFT</dt> 
<dd>Shift amount to get the value of NVM Command Set</dd> 
<dt>NVME_IOCS_IOCSC_NVMCS_MASK</dt> 
<dd>Mask to get the value of NVM Command Set</dd> 
<dt>NVME_IOCS_IOCSC_KVCS_SHIFT</dt> 
<dd>Shift amount to get the value of Key Value Command Set</dd> 
<dt>NVME_IOCS_IOCSC_KVCS_MASK</dt> 
<dd>Mask to get the value of Key Value Command Set</dd> 
<dt>NVME_IOCS_IOCSC_ZNSCS_SHIFT</dt> 
<dd>Shift amount to get the value of Zoned Namespace Command Set</dd> 
<dt>NVME_IOCS_IOCSC_ZNSCS_MASK</dt> 
<dd>Mask to get the value of Zoned Namespace Command Set</dd> 
<dt>NVME_IOCS_IOCSC_SLMCS_SHIFT</dt> 
<dd>Shift amount to get the value of Subsystem Local Memory Command Set</dd> 
<dt>NVME_IOCS_IOCSC_SLMCS_MASK</dt> 
<dd>Mask to get the value of Subsystem Local Memory Command Set</dd> 
<dt>NVME_IOCS_IOCSC_CPNCS_SHIFT</dt> 
<dd>Shift amount to get the value of Computational Programs Namespace Command Set</dd> 
<dt>NVME_IOCS_IOCSC_CPNCS_MASK</dt> 
<dd>Mask to get the value of Computational Programs Namespace Command Set</dd>
</dl>
