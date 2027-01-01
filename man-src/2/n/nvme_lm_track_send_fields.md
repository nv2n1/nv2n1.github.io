---
title: "nvme_lm_track_send_fields(2)"
name: "nvme_lm_track_send_fields"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_track_send_fields/"
description: "enum nvme_lm_track_send_fields – Track Send command fields"
---

<p>enum nvme_lm_track_send_fields – Track Send command fields</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lm_track_send_fields { NVME_LM_TRACK_SEND_MOS_SHIFT , NVME_LM_TRACK_SEND_MOS_MASK , NVME_LM_TRACK_SEND_SEL_SHIFT , NVME_LM_TRACK_SEND_SEL_MASK , NVME_LM_SEL_LOG_USER_DATA_CHANGES , NVME_LM_SEL_TRACK_MEMORY_CHANGES , NVME_LM_LACT_SHIFT , NVME_LM_LACT_MASK , NVME_LM_LACT_STOP_LOGGING , NVME_LM_LACT_START_LOGGING</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LM_TRACK_SEND_MOS_SHIFT</dt> 
<dd>Shift to set Management Operation Specific (MOS) field</dd> 
<dt>NVME_LM_TRACK_SEND_MOS_MASK</dt> 
<dd>Mask to set MOS field</dd> 
<dt>NVME_LM_TRACK_SEND_SEL_SHIFT</dt> 
<dd>Shift to set Select (SEL) field</dd> 
<dt>NVME_LM_TRACK_SEND_SEL_MASK</dt> 
<dd>Mask to set SEL field</dd> 
<dt>NVME_LM_SEL_LOG_USER_DATA_CHANGES</dt> 
<dd>Log User Data Changes select option</dd> 
<dt>NVME_LM_SEL_TRACK_MEMORY_CHANGES</dt> 
<dd>Track Memory Changes select option</dd> 
<dt>NVME_LM_LACT_SHIFT</dt> 
<dd>Shift to set Logging Action (LACT) relative to MOS</dd> 
<dt>NVME_LM_LACT_MASK</dt> 
<dd>Mask to set LACT relative to MOS</dd> 
<dt>NVME_LM_LACT_STOP_LOGGING</dt> 
<dd>The controller shall stop logging user data changes to namespaces attached to the controller associated with the User Data Migration Queue specified in the CDQ ID.</dd> 
<dt>NVME_LM_LACT_START_LOGGING</dt> 
<dd>The controller shall start logging user data changes to namespaces attached to the controller associated with the User Data Migration Queue into that User Data Migration Queue where those user data changes are caused by the controller associated with that User Data Migration Queue processing commands.</dd>
</dl>
