---
title: "nvme_persistent_event_types(2)"
name: "nvme_persistent_event_types"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_persistent_event_types/"
description: "enum nvme_persistent_event_types – Persistent event log events"
---

<p>enum nvme_persistent_event_types – Persistent event log events</p> <h2>SYNOPSIS</h2>
<p>enum nvme_persistent_event_types { NVME_PEL_SMART_HEALTH_EVENT , NVME_PEL_FW_COMMIT_EVENT , NVME_PEL_TIMESTAMP_EVENT , NVME_PEL_POWER_ON_RESET_EVENT , NVME_PEL_NSS_HW_ERROR_EVENT , NVME_PEL_CHANGE_NS_EVENT , NVME_PEL_FORMAT_START_EVENT , NVME_PEL_FORMAT_COMPLETION_EVENT , NVME_PEL_SANITIZE_START_EVENT , NVME_PEL_SANITIZE_COMPLETION_EVENT , NVME_PEL_SET_FEATURE_EVENT , NVME_PEL_TELEMETRY_CRT , NVME_PEL_THERMAL_EXCURSION_EVENT , NVME_PEL_SANITIZE_MEDIA_VERIF_EVENT , NVME_PEL_VENDOR_SPECIFIC_EVENT , NVME_PEL_TCG_DEFINED_EVENT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_PEL_SMART_HEALTH_EVENT</dt> 
<dd>SMART / Health Log Snapshot Event</dd> 
<dt>NVME_PEL_FW_COMMIT_EVENT</dt> 
<dd>Firmware Commit Event</dd> 
<dt>NVME_PEL_TIMESTAMP_EVENT</dt> 
<dd>Timestamp Change Event</dd> 
<dt>NVME_PEL_POWER_ON_RESET_EVENT</dt> 
<dd>Power-on or Reset Event</dd> 
<dt>NVME_PEL_NSS_HW_ERROR_EVENT</dt> 
<dd>NVM Subsystem Hardware Error Event</dd> 
<dt>NVME_PEL_CHANGE_NS_EVENT</dt> 
<dd>Change Namespace Event</dd> 
<dt>NVME_PEL_FORMAT_START_EVENT</dt> 
<dd>Format NVM Start Event</dd> 
<dt>NVME_PEL_FORMAT_COMPLETION_EVENT</dt> 
<dd>Format NVM Completion Event</dd> 
<dt>NVME_PEL_SANITIZE_START_EVENT</dt> 
<dd>Sanitize Start Event</dd> 
<dt>NVME_PEL_SANITIZE_COMPLETION_EVENT</dt> 
<dd>Sanitize Completion Event</dd> 
<dt>NVME_PEL_SET_FEATURE_EVENT</dt> 
<dd>Set Feature Event</dd> 
<dt>NVME_PEL_TELEMETRY_CRT</dt> 
<dd>Telemetry Log Create Event</dd> 
<dt>NVME_PEL_THERMAL_EXCURSION_EVENT</dt> 
<dd>Thermal Excursion Event</dd> 
<dt>NVME_PEL_SANITIZE_MEDIA_VERIF_EVENT</dt> 
<dd>Sanitize Media Verification Event</dd> 
<dt>NVME_PEL_VENDOR_SPECIFIC_EVENT</dt> 
<dd>Vendor Specific Event</dd> 
<dt>NVME_PEL_TCG_DEFINED_EVENT</dt> 
<dd>TCG Defined Event</dd>
</dl>
