---
title: "nvme_cap(2)"
name: "nvme_cap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cap/"
description: "enum nvme_cap – This field indicates the controller capabilities register"
---

<p>enum nvme_cap – This field indicates the controller capabilities register</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cap { NVME_CAP_MQES_SHIFT , NVME_CAP_CQR_SHIFT , NVME_CAP_AMS_SHIFT , NVME_CAP_TO_SHIFT , NVME_CAP_DSTRD_SHIFT , NVME_CAP_NSSRC_SHIFT , NVME_CAP_CSS_SHIFT , NVME_CAP_BPS_SHIFT , NVME_CAP_CPS_SHIFT , NVME_CAP_MPSMIN_SHIFT , NVME_CAP_MPSMAX_SHIFT , NVME_CAP_PMRS_SHIFT , NVME_CAP_CMBS_SHIFT , NVME_CAP_NSSS_SHIFT , NVME_CAP_CRMS_SHIFT , NVME_CAP_MQES_MASK , NVME_CAP_CQR_MASK , NVME_CAP_AMS_MASK , NVME_CAP_TO_MASK , NVME_CAP_DSTRD_MASK , NVME_CAP_NSSRC_MASK , NVME_CAP_CSS_MASK , NVME_CAP_BPS_MASK , NVME_CAP_CPS_MASK , NVME_CAP_MPSMIN_MASK , NVME_CAP_MPSMAX_MASK , NVME_CAP_PMRS_MASK , NVME_CAP_CMBS_MASK , NVME_CAP_NSSS_MASK , NVME_CAP_CRMS_MASK , NVME_CAP_AMS_WRR , NVME_CAP_AMS_VS , NVME_CAP_CSS_NVM , NVME_CAP_CSS_CSI , NVME_CAP_CSS_ADMIN , NVME_CAP_CPS_NONE , NVME_CAP_CPS_CTRL , NVME_CAP_CPS_DOMAIN , NVME_CAP_CPS_NVMS , NVME_CAP_CRWMS , NVME_CAP_CRIMS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CAP_MQES_SHIFT</dt> 
<dd>Shift amount to get the maximum queue entries supported</dd> 
<dt>NVME_CAP_CQR_SHIFT</dt> 
<dd>Shift amount to get the contiguous queues required</dd> 
<dt>NVME_CAP_AMS_SHIFT</dt> 
<dd>Shift amount to get the arbitration mechanism supported</dd> 
<dt>NVME_CAP_TO_SHIFT</dt> 
<dd>Shift amount to get the timeout</dd> 
<dt>NVME_CAP_DSTRD_SHIFT</dt> 
<dd>Shift amount to get the doorbell stride</dd> 
<dt>NVME_CAP_NSSRC_SHIFT</dt> 
<dd>Shift amount to get the NVM subsystem reset supported</dd> 
<dt>NVME_CAP_CSS_SHIFT</dt> 
<dd>Shift amount to get the command sets supported</dd> 
<dt>NVME_CAP_BPS_SHIFT</dt> 
<dd>Shift amount to get the boot partition support</dd> 
<dt>NVME_CAP_CPS_SHIFT</dt> 
<dd>Shift amount to get the controller power scope</dd> 
<dt>NVME_CAP_MPSMIN_SHIFT</dt> 
<dd>Shift amount to get the memory page size minimum</dd> 
<dt>NVME_CAP_MPSMAX_SHIFT</dt> 
<dd>Shift amount to get the memory page size maximum</dd> 
<dt>NVME_CAP_PMRS_SHIFT</dt> 
<dd>Shift amount to get the persistent memory region supported</dd> 
<dt>NVME_CAP_CMBS_SHIFT</dt> 
<dd>Shift amount to get the controller memory buffer supported</dd> 
<dt>NVME_CAP_NSSS_SHIFT</dt> 
<dd>Shift amount to get the NVM subsystem shutdown supported</dd> 
<dt>NVME_CAP_CRMS_SHIFT</dt> 
<dd>Shift amount to get the controller ready modes supported</dd> 
<dt>NVME_CAP_MQES_MASK</dt> 
<dd>Mask to get the maximum queue entries supported</dd> 
<dt>NVME_CAP_CQR_MASK</dt> 
<dd>Mask to get the contiguous queues required</dd> 
<dt>NVME_CAP_AMS_MASK</dt> 
<dd>Mask to get the arbitration mechanism supported</dd> 
<dt>NVME_CAP_TO_MASK</dt> 
<dd>Mask to get the timeout</dd> 
<dt>NVME_CAP_DSTRD_MASK</dt> 
<dd>Mask to get the doorbell stride</dd> 
<dt>NVME_CAP_NSSRC_MASK</dt> 
<dd>Mask to get the NVM subsystem reset supported</dd> 
<dt>NVME_CAP_CSS_MASK</dt> 
<dd>Mask to get the command sets supported</dd> 
<dt>NVME_CAP_BPS_MASK</dt> 
<dd>Mask to get the boot partition support</dd> 
<dt>NVME_CAP_CPS_MASK</dt> 
<dd>Mask to get the controller power scope</dd> 
<dt>NVME_CAP_MPSMIN_MASK</dt> 
<dd>Mask to get the memory page size minimum</dd> 
<dt>NVME_CAP_MPSMAX_MASK</dt> 
<dd>Mask to get the memory page size maximum</dd> 
<dt>NVME_CAP_PMRS_MASK</dt> 
<dd>Mask to get the persistent memory region supported</dd> 
<dt>NVME_CAP_CMBS_MASK</dt> 
<dd>Mask to get the controller memory buffer supported</dd> 
<dt>NVME_CAP_NSSS_MASK</dt> 
<dd>Mask to get the NVM subsystem shutdown supported</dd> 
<dt>NVME_CAP_CRMS_MASK</dt> 
<dd>Mask to get the controller ready modes supported</dd> 
<dt>NVME_CAP_AMS_WRR</dt> 
<dd>Weighted round robin with urgent priority class</dd> 
<dt>NVME_CAP_AMS_VS</dt> 
<dd>Vendor specific</dd> 
<dt>NVME_CAP_CSS_NVM</dt> 
<dd>NVM command set or a discovery controller</dd> 
<dt>NVME_CAP_CSS_CSI</dt> 
<dd>Controller supports one or more I/O command sets</dd> 
<dt>NVME_CAP_CSS_ADMIN</dt> 
<dd>No I/O command set is supported</dd> 
<dt>NVME_CAP_CPS_NONE</dt> 
<dd>Not reported</dd> 
<dt>NVME_CAP_CPS_CTRL</dt> 
<dd>Controller scope</dd> 
<dt>NVME_CAP_CPS_DOMAIN</dt> 
<dd>Domain scope</dd> 
<dt>NVME_CAP_CPS_NVMS</dt> 
<dd>NVM subsystem scope</dd> 
<dt>NVME_CAP_CRWMS</dt> 
<dd>Controller ready with media support</dd> 
<dt>NVME_CAP_CRIMS</dt> 
<dd>Controller ready independent of media support</dd>
</dl>
