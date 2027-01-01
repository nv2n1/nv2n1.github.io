---
title: "nvme_smart_crit(2)"
name: "nvme_smart_crit"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_smart_crit/"
description: "enum nvme_smart_crit – Critical Warning"
---

<p>enum nvme_smart_crit – Critical Warning</p> <h2>SYNOPSIS</h2>
<p>enum nvme_smart_crit { NVME_SMART_CW_ASCBT_SHIFT , NVME_SMART_CW_TTC_SHIFT , NVME_SMART_CW_NDR_SHIFT , NVME_SMART_CW_AMRO_SHIFT , NVME_SMART_CW_VMBF_SHIFT , NVME_SMART_CW_PMRRO_SHIFT , NVME_SMART_CW_ASCBT_MASK , NVME_SMART_CW_TTC_MASK , NVME_SMART_CW_NDR_MASK , NVME_SMART_CW_AMRO_MASK , NVME_SMART_CW_VMBF_MASK , NVME_SMART_CW_PMRRO_MASK , NVME_SMART_CRIT_SPARE , NVME_SMART_CRIT_TEMPERATURE , NVME_SMART_CRIT_DEGRADED , NVME_SMART_CRIT_MEDIA , NVME_SMART_CRIT_VOLATILE_MEMORY , NVME_SMART_CRIT_PMR_RO</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_SMART_CW_ASCBT_SHIFT</dt> 
<dd>Shift amount to get the available spare capacity has fallen below the threshold.</dd> 
<dt>NVME_SMART_CW_TTC_SHIFT</dt> 
<dd>Shift amount to get the temperature is either greater than or equal to an over temperature threshold; or less than or equal to an under temperature threshold.</dd> 
<dt>NVME_SMART_CW_NDR_SHIFT</dt> 
<dd>Shift amount to get the NVM subsystem reliability has been degraded due to significant media related errors or any internal error that degrades NVM subsystem reliability.</dd> 
<dt>NVME_SMART_CW_AMRO_SHIFT</dt> 
<dd>Shift amount to get the all of the media has been placed in read only mode. The controller shall not set this bit if the read-only condition on the media is a result of a change in the write protection state of a namespace.</dd> 
<dt>NVME_SMART_CW_VMBF_SHIFT</dt> 
<dd>Shift amount to get the volatile memory backup device has failed. This field is only valid if the controller has a volatile memory backup solution.</dd> 
<dt>NVME_SMART_CW_PMRRO_SHIFT</dt> 
<dd>Shift amount to get the Persistent Memory Region has become read-only or unreliable.</dd> 
<dt>NVME_SMART_CW_ASCBT_MASK</dt> 
<dd>If set, then the available spare capacity has fallen below the threshold.</dd> 
<dt>NVME_SMART_CW_TTC_MASK</dt> 
<dd>Mask to get the temperature is either greater than or equal to an over temperature threshold; or less than or equal to an under temperature threshold.</dd> 
<dt>NVME_SMART_CW_NDR_MASK</dt> 
<dd>Mask to get the NVM subsystem reliability has been degraded due to significant media related errors or any internal error that degrades NVM subsystem reliability.</dd> 
<dt>NVME_SMART_CW_AMRO_MASK</dt> 
<dd>Mask to get the all of the media has been placed in read only mode. The controller shall not set this bit if the read-only condition on the media is a result of a change in the write protection state of a namespace.</dd> 
<dt>NVME_SMART_CW_VMBF_MASK</dt> 
<dd>Mask to get the volatile memory backup device has failed. This field is only valid if the controller has a volatile memory backup solution.</dd> 
<dt>NVME_SMART_CW_PMRRO_MASK</dt> 
<dd>Mask to get the Persistent Memory Region has become read-only or unreliable.</dd> 
<dt>NVME_SMART_CRIT_SPARE</dt> 
<dd>If set, then the available spare capacity has fallen below the threshold.</dd> 
<dt>NVME_SMART_CRIT_TEMPERATURE</dt> 
<dd>If set, then a temperature is either greater than or equal to an over temperature threshold; or less than or equal to an under temperature threshold.</dd> 
<dt>NVME_SMART_CRIT_DEGRADED</dt> 
<dd>If set, then the NVM subsystem reliability has been degraded due to significant media related errors or any internal error that degrades NVM subsystem reliability.</dd> 
<dt>NVME_SMART_CRIT_MEDIA</dt> 
<dd>If set, then all of the media has been placed in read only mode. The controller shall not set this bit if the read-only condition on the media is a result of a change in the write protection state of a namespace.</dd> 
<dt>NVME_SMART_CRIT_VOLATILE_MEMORY</dt> 
<dd>If set, then the volatile memory backup device has failed. This field is only valid if the controller has a volatile memory backup solution.</dd> 
<dt>NVME_SMART_CRIT_PMR_RO</dt> 
<dd>If set, then the Persistent Memory Region has become read-only or unreliable.</dd>
</dl>
