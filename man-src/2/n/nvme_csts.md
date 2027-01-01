---
title: "nvme_csts(2)"
name: "nvme_csts"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_csts/"
description: "enum nvme_csts – This field indicates the controller status register"
---

<p>enum nvme_csts – This field indicates the controller status register</p> <h2>SYNOPSIS</h2>
<p>enum nvme_csts { NVME_CSTS_RDY_SHIFT , NVME_CSTS_CFS_SHIFT , NVME_CSTS_SHST_SHIFT , NVME_CSTS_NSSRO_SHIFT , NVME_CSTS_PP_SHIFT , NVME_CSTS_ST_SHIFT , NVME_CSTS_RDY_MASK , NVME_CSTS_CFS_MASK , NVME_CSTS_SHST_MASK , NVME_CSTS_NSSRO_MASK , NVME_CSTS_PP_MASK , NVME_CSTS_ST_MASK , NVME_CSTS_SHST_NORMAL , NVME_CSTS_SHST_OCCUR , NVME_CSTS_SHST_CMPLT , NVME_CSTS_SHN_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CSTS_RDY_SHIFT</dt> 
<dd>Shift amount to get the ready</dd> 
<dt>NVME_CSTS_CFS_SHIFT</dt> 
<dd>Shift amount to get the controller fatal status</dd> 
<dt>NVME_CSTS_SHST_SHIFT</dt> 
<dd>Shift amount to get the shutdown status</dd> 
<dt>NVME_CSTS_NSSRO_SHIFT</dt> 
<dd>Shift amount to get the NVM subsystem reset occurred</dd> 
<dt>NVME_CSTS_PP_SHIFT</dt> 
<dd>Shift amount to get the processing paused</dd> 
<dt>NVME_CSTS_ST_SHIFT</dt> 
<dd>Shift amount to get the shutdown type</dd> 
<dt>NVME_CSTS_RDY_MASK</dt> 
<dd>Mask to get the ready</dd> 
<dt>NVME_CSTS_CFS_MASK</dt> 
<dd>Mask to get the controller fatal status</dd> 
<dt>NVME_CSTS_SHST_MASK</dt> 
<dd>Mask to get the shutdown status</dd> 
<dt>NVME_CSTS_NSSRO_MASK</dt> 
<dd>Mask to get the NVM subsystem reset occurred</dd> 
<dt>NVME_CSTS_PP_MASK</dt> 
<dd>Mask to get the processing paused</dd> 
<dt>NVME_CSTS_ST_MASK</dt> 
<dd>Mask to get the shutdown type</dd> 
<dt>NVME_CSTS_SHST_NORMAL</dt> 
<dd>Normal operation</dd> 
<dt>NVME_CSTS_SHST_OCCUR</dt> 
<dd>Shutdown processing occurring</dd> 
<dt>NVME_CSTS_SHST_CMPLT</dt> 
<dd>Shutdown processing complete</dd> 
<dt>NVME_CSTS_SHN_MASK</dt> 
<dd>Deprecated mask to get the shutdown status</dd>
</dl>
