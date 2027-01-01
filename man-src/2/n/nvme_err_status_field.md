---
title: "nvme_err_status_field(2)"
name: "nvme_err_status_field"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_err_status_field/"
description: "enum nvme_err_status_field – This field indicates the error information log entry status field"
---

<p>enum nvme_err_status_field – This field indicates the error information log entry status field</p> <h2>SYNOPSIS</h2>
<p>enum nvme_err_status_field { NVME_ERR_SF_PHASE_TAG_SHIFT , NVME_ERR_SF_STATUS_FIELD_SHIFT , NVME_ERR_SF_PHASE_TAG_MASK , NVME_ERR_SF_STATUS_FIELD_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_ERR_SF_PHASE_TAG_SHIFT</dt> 
<dd>Shift amount to get the phase tag</dd> 
<dt>NVME_ERR_SF_STATUS_FIELD_SHIFT</dt> 
<dd>Shift amount to get the status field</dd> 
<dt>NVME_ERR_SF_PHASE_TAG_MASK</dt> 
<dd>Mask to get the phase tag</dd> 
<dt>NVME_ERR_SF_STATUS_FIELD_MASK</dt> 
<dd>Mask to get the status field</dd>
</dl>
