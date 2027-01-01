---
title: "nvme_sanitize_sstat(2)"
name: "nvme_sanitize_sstat"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_sanitize_sstat/"
description: "enum nvme_sanitize_sstat – Sanitize Status (SSTAT)"
---

<p>enum nvme_sanitize_sstat – Sanitize Status (SSTAT)</p> <h2>SYNOPSIS</h2>
<p>enum nvme_sanitize_sstat { NVME_SANITIZE_SSTAT_STATUS_SHIFT , NVME_SANITIZE_SSTAT_STATUS_MASK , NVME_SANITIZE_SSTAT_STATUS_NEVER_SANITIZED , NVME_SANITIZE_SSTAT_STATUS_COMPLETE_SUCCESS , NVME_SANITIZE_SSTAT_STATUS_IN_PROGESS , NVME_SANITIZE_SSTAT_STATUS_COMPLETED_FAILED , NVME_SANITIZE_SSTAT_STATUS_ND_COMPLETE_SUCCESS , NVME_SANITIZE_SSTAT_COMPLETED_PASSES_SHIFT , NVME_SANITIZE_SSTAT_COMPLETED_PASSES_MASK , NVME_SANITIZE_SSTAT_GLOBAL_DATA_ERASED_SHIFT , NVME_SANITIZE_SSTAT_GLOBAL_DATA_ERASED_MASK , NVME_SANITIZE_SSTAT_GLOBAL_DATA_ERASED , NVME_SANITIZE_SSTAT_MVCNCLD_SHIFT , NVME_SANITIZE_SSTAT_MVCNCLD_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_SANITIZE_SSTAT_STATUS_SHIFT</dt> 
<dd>Shift amount to get the status value of the most recent sanitize operation from the <i>struct nvme_sanitize_log_page</i>.sstat field.</dd> 
<dt>NVME_SANITIZE_SSTAT_STATUS_MASK</dt> 
<dd>Mask to get the status value of the most recent sanitize operation.</dd> 
<dt>NVME_SANITIZE_SSTAT_STATUS_NEVER_SANITIZED</dt> 
<dd>The NVM subsystem has never been sanitized.</dd> 
<dt>NVME_SANITIZE_SSTAT_STATUS_COMPLETE_SUCCESS</dt> 
<dd>The most recent sanitize operation completed successfully including any additional media modification.</dd> 
<dt>NVME_SANITIZE_SSTAT_STATUS_IN_PROGESS</dt> 
<dd>A sanitize operation is currently in progress.</dd> 
<dt>NVME_SANITIZE_SSTAT_STATUS_COMPLETED_FAILED</dt> 
<dd>The most recent sanitize operation failed.</dd> 
<dt>NVME_SANITIZE_SSTAT_STATUS_ND_COMPLETE_SUCCESS</dt> 
<dd>The most recent sanitize operation for which No-Deallocate After Sanitize was requested has completed successfully with deallocation of all user data.</dd> 
<dt>NVME_SANITIZE_SSTAT_COMPLETED_PASSES_SHIFT</dt> 
<dd>Shift amount to get the number of completed passes if the most recent sanitize operation was an Overwrite. This value shall be cleared to 0h if the most recent sanitize operation was not an Overwrite.</dd> 
<dt>NVME_SANITIZE_SSTAT_COMPLETED_PASSES_MASK</dt> 
<dd>Mask to get the number of completed passes.</dd> 
<dt>NVME_SANITIZE_SSTAT_GLOBAL_DATA_ERASED_SHIFT</dt> 
<dd>Shift amount to get the Global Data Erased value from the <i>struct nvme_sanitize_log_page</i>.sstat field.</dd> 
<dt>NVME_SANITIZE_SSTAT_GLOBAL_DATA_ERASED_MASK</dt> 
<dd>Mask to get the Global Data Erased value.</dd> 
<dt>NVME_SANITIZE_SSTAT_GLOBAL_DATA_ERASED</dt> 
<dd>Global Data Erased: if set, then no namespace user data in the NVM subsystem has been written to and no Persistent Memory Region in the NVM subsystem has been enabled since being manufactured and the NVM subsystem has never been sanitized; or since the most recent successful sanitize operation.</dd> 
<dt>NVME_SANITIZE_SSTAT_MVCNCLD_SHIFT</dt> 
<dd>Shift amount to get the value of Media Verification Canceled bit of Sanitize status field.</dd> 
<dt>NVME_SANITIZE_SSTAT_MVCNCLD_MASK</dt> 
<dd>Mask to get the value of Media Verification Canceled bit of Sanitize status field.</dd>
</dl>
