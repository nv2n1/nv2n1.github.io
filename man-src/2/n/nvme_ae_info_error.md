---
title: "nvme_ae_info_error(2)"
name: "nvme_ae_info_error"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ae_info_error/"
description: "enum nvme_ae_info_error – Asynchronous Event Information – Error Status"
---

<p>enum nvme_ae_info_error – Asynchronous Event Information - Error Status</p> <h2>SYNOPSIS</h2>
<p>enum nvme_ae_info_error { NVME_AER_ERROR_INVALID_DB_REG , NVME_AER_ERROR_INVALID_DB_VAL , NVME_AER_ERROR_DIAG_FAILURE , NVME_AER_ERROR_PERSISTENT_INTERNAL_ERROR , NVME_AER_ERROR_TRANSIENT_INTERNAL_ERROR , NVME_AER_ERROR_FW_IMAGE_LOAD_ERROR</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_AER_ERROR_INVALID_DB_REG</dt> 
<dd>Write to Invalid Doorbell Register</dd> 
<dt>NVME_AER_ERROR_INVALID_DB_VAL</dt> 
<dd>Invalid Doorbell Write Value</dd> 
<dt>NVME_AER_ERROR_DIAG_FAILURE</dt> 
<dd>Diagnostic Failure</dd> 
<dt>NVME_AER_ERROR_PERSISTENT_INTERNAL_ERROR</dt> 
<dd>Persistent Internal Error</dd> 
<dt>NVME_AER_ERROR_TRANSIENT_INTERNAL_ERROR</dt> 
<dd>Transient Internal Error</dd> 
<dt>NVME_AER_ERROR_FW_IMAGE_LOAD_ERROR</dt> 
<dd>Firmware Image Load Error</dd>
</dl>
