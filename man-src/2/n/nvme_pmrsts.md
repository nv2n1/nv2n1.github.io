---
title: "nvme_pmrsts(2)"
name: "nvme_pmrsts"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmrsts/"
description: "enum nvme_pmrsts – This field indicates the persistent memory region status"
---

<p>enum nvme_pmrsts – This field indicates the persistent memory region status</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pmrsts { NVME_PMRSTS_ERR_SHIFT , NVME_PMRSTS_NRDY_SHIFT , NVME_PMRSTS_HSTS_SHIFT , NVME_PMRSTS_CBAI_SHIFT , NVME_PMRSTS_ERR_MASK , NVME_PMRSTS_NRDY_MASK , NVME_PMRSTS_HSTS_MASK , NVME_PMRSTS_CBAI_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PMRSTS_ERR_SHIFT</dt> 
<dd>Shift amount to get the error</dd> 
<dt>NVME_PMRSTS_NRDY_SHIFT</dt> 
<dd>Shift amount to get the not ready</dd> 
<dt>NVME_PMRSTS_HSTS_SHIFT</dt> 
<dd>Shift amount to get the health status</dd> 
<dt>NVME_PMRSTS_CBAI_SHIFT</dt> 
<dd>Shift amount to get the controller base address invalid</dd> 
<dt>NVME_PMRSTS_ERR_MASK</dt> 
<dd>Mask to get the error</dd> 
<dt>NVME_PMRSTS_NRDY_MASK</dt> 
<dd>Mask to get the not ready</dd> 
<dt>NVME_PMRSTS_HSTS_MASK</dt> 
<dd>Mask to get the health status</dd> 
<dt>NVME_PMRSTS_CBAI_MASK</dt> 
<dd>Mask to get the controller base address invalid</dd>
</dl>
