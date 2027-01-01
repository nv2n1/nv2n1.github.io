---
title: "nvme_nvmeset_pl_status(2)"
name: "nvme_nvmeset_pl_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_nvmeset_pl_status/"
description: "enum nvme_nvmeset_pl_status – Predictable Latency Per NVM Set Log – Status"
---

<p>enum nvme_nvmeset_pl_status – Predictable Latency Per NVM Set Log - Status</p> <h2>SYNOPSIS</h2>
<p>enum nvme_nvmeset_pl_status { NVME_NVMSET_PL_STATUS_DISABLED , NVME_NVMSET_PL_STATUS_DTWIN , NVME_NVMSET_PL_STATUS_NDWIN</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NVMSET_PL_STATUS_DISABLED</dt> 
<dd>Not used (Predictable Latency Mode not enabled)</dd> 
<dt>NVME_NVMSET_PL_STATUS_DTWIN</dt> 
<dd>Deterministic Window (DTWIN)</dd> 
<dt>NVME_NVMSET_PL_STATUS_NDWIN</dt> 
<dd>Non-Deterministic Window (NDWIN)</dd>
</dl>
