---
title: "nvme_pmrcap(2)"
name: "nvme_pmrcap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_pmrcap/"
description: "enum nvme_pmrcap – This field indicates the persistent memory region capabilities"
---

<p>enum nvme_pmrcap – This field indicates the persistent memory region capabilities</p> <h2>SYNOPSIS</h2>
<p>enum nvme_pmrcap { NVME_PMRCAP_RDS_SHIFT , NVME_PMRCAP_WDS_SHIFT , NVME_PMRCAP_BIR_SHIFT , NVME_PMRCAP_PMRTU_SHIFT , NVME_PMRCAP_PMRWBM_SHIFT , NVME_PMRCAP_PMRTO_SHIFT , NVME_PMRCAP_CMSS_SHIFT , NVME_PMRCAP_PMRWMB_SHIFT , NVME_PMRCAP_RDS_MASK , NVME_PMRCAP_WDS_MASK , NVME_PMRCAP_BIR_MASK , NVME_PMRCAP_PMRTU_MASK , NVME_PMRCAP_PMRWBM_MASK , NVME_PMRCAP_PMRTO_MASK , NVME_PMRCAP_CMSS_MASK , NVME_PMRCAP_PMRWMB_MASK , NVME_PMRCAP_PMRTU_500MS , NVME_PMRCAP_PMRTU_60S</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PMRCAP_RDS_SHIFT</dt> 
<dd>Shift amount to get the read data support</dd> 
<dt>NVME_PMRCAP_WDS_SHIFT</dt> 
<dd>Shift amount to get the write data support</dd> 
<dt>NVME_PMRCAP_BIR_SHIFT</dt> 
<dd>Shift amount to get the base indicator register</dd> 
<dt>NVME_PMRCAP_PMRTU_SHIFT</dt> 
<dd>Shift amount to get the persistent memory region time units</dd> 
<dt>NVME_PMRCAP_PMRWBM_SHIFT</dt> 
<dd>Shift amount to get the persistent memory region write barrier mechanisms</dd> 
<dt>NVME_PMRCAP_PMRTO_SHIFT</dt> 
<dd>Shift amount to get the persistent memory region timeout</dd> 
<dt>NVME_PMRCAP_CMSS_SHIFT</dt> 
<dd>Shift amount to get the controller memory space supported</dd> 
<dt>NVME_PMRCAP_PMRWMB_SHIFT</dt> 
<dd>Deprecated shift amount to get the persistent memory region write barrier mechanisms</dd> 
<dt>NVME_PMRCAP_RDS_MASK</dt> 
<dd>Mask to get the read data support</dd> 
<dt>NVME_PMRCAP_WDS_MASK</dt> 
<dd>Mask to get the write data support</dd> 
<dt>NVME_PMRCAP_BIR_MASK</dt> 
<dd>Mask to get the base indicator register</dd> 
<dt>NVME_PMRCAP_PMRTU_MASK</dt> 
<dd>Mask to get the persistent memory region time units</dd> 
<dt>NVME_PMRCAP_PMRWBM_MASK</dt> 
<dd>Mask to get the persistent memory region write barrier mechanisms</dd> 
<dt>NVME_PMRCAP_PMRTO_MASK</dt> 
<dd>Mask to get the persistent memory region timeout</dd> 
<dt>NVME_PMRCAP_CMSS_MASK</dt> 
<dd>Mask to get the controller memory space supported</dd> 
<dt>NVME_PMRCAP_PMRWMB_MASK</dt> 
<dd>Deprecated mask to get the persistent memory region write barrier mechanisms</dd> 
<dt>NVME_PMRCAP_PMRTU_500MS</dt> 
<dd>500 milliseconds</dd> 
<dt>NVME_PMRCAP_PMRTU_60S</dt> 
<dd>minutes</dd>
</dl>
