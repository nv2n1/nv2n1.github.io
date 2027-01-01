---
title: "nvme_cmd_get_log_lid(2)"
name: "nvme_cmd_get_log_lid"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_get_log_lid/"
description: "enum nvme_cmd_get_log_lid – Get Log Page -Log Page Identifiers"
---

<p>enum nvme_cmd_get_log_lid – Get Log Page -Log Page Identifiers</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmd_get_log_lid { NVME_LOG_LID_SUPPORTED_LOG_PAGES , NVME_LOG_LID_ERROR , NVME_LOG_LID_SMART , NVME_LOG_LID_FW_SLOT , NVME_LOG_LID_CHANGED_NS , NVME_LOG_LID_CMD_EFFECTS , NVME_LOG_LID_DEVICE_SELF_TEST , NVME_LOG_LID_TELEMETRY_HOST , NVME_LOG_LID_TELEMETRY_CTRL , NVME_LOG_LID_ENDURANCE_GROUP , NVME_LOG_LID_PREDICTABLE_LAT_NVMSET , NVME_LOG_LID_PREDICTABLE_LAT_AGG , NVME_LOG_LID_ANA , NVME_LOG_LID_PERSISTENT_EVENT , NVME_LOG_LID_LBA_STATUS , NVME_LOG_LID_ENDURANCE_GRP_EVT , NVME_LOG_LID_MEDIA_UNIT_STATUS , NVME_LOG_LID_SUPPORTED_CAP_CONFIG_LIST , NVME_LOG_LID_FID_SUPPORTED_EFFECTS , NVME_LOG_LID_MI_CMD_SUPPORTED_EFFECTS , NVME_LOG_LID_CMD_AND_FEAT_LOCKDOWN , NVME_LOG_LID_BOOT_PARTITION , NVME_LOG_LID_ROTATIONAL_MEDIA_INFO , NVME_LOG_LID_DISPERSED_NS_PARTICIPATING_NSS , NVME_LOG_LID_MGMT_ADDR_LIST , NVME_LOG_LID_PHY_RX_EOM , NVME_LOG_LID_REACHABILITY_GROUPS , NVME_LOG_LID_REACHABILITY_ASSOCIATIONS , NVME_LOG_LID_CHANGED_ALLOC_NS_LIST , NVME_LOG_LID_FDP_CONFIGS , NVME_LOG_LID_FDP_RUH_USAGE , NVME_LOG_LID_FDP_STATS , NVME_LOG_LID_FDP_EVENTS , NVME_LOG_LID_DISCOVER , NVME_LOG_LID_HOST_DISCOVER , NVME_LOG_LID_AVE_DISCOVER , NVME_LOG_LID_PULL_MODEL_DDC_REQ , NVME_LOG_LID_RESERVATION , NVME_LOG_LID_SANITIZE , NVME_LOG_LID_ZNS_CHANGED_ZONES</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LOG_LID_SUPPORTED_LOG_PAGES</dt> 
<dd>Supported Log Pages</dd> 
<dt>NVME_LOG_LID_ERROR</dt> 
<dd>Error Information</dd> 
<dt>NVME_LOG_LID_SMART</dt> 
<dd>SMART / Health Information</dd> 
<dt>NVME_LOG_LID_FW_SLOT</dt> 
<dd>Firmware Slot Information</dd> 
<dt>NVME_LOG_LID_CHANGED_NS</dt> 
<dd>Changed Namespace List</dd> 
<dt>NVME_LOG_LID_CMD_EFFECTS</dt> 
<dd>Commands Supported and Effects</dd> 
<dt>NVME_LOG_LID_DEVICE_SELF_TEST</dt> 
<dd>Device Self-test</dd> 
<dt>NVME_LOG_LID_TELEMETRY_HOST</dt> 
<dd>Telemetry Host-Initiated</dd> 
<dt>NVME_LOG_LID_TELEMETRY_CTRL</dt> 
<dd>Telemetry Controller-Initiated</dd> 
<dt>NVME_LOG_LID_ENDURANCE_GROUP</dt> 
<dd>Endurance Group Information</dd> 
<dt>NVME_LOG_LID_PREDICTABLE_LAT_NVMSET</dt> 
<dd>Predictable Latency Per NVM Set</dd> 
<dt>NVME_LOG_LID_PREDICTABLE_LAT_AGG</dt> 
<dd>Predictable Latency Event Aggregate</dd> 
<dt>NVME_LOG_LID_ANA</dt> 
<dd>Asymmetric Namespace Access</dd> 
<dt>NVME_LOG_LID_PERSISTENT_EVENT</dt> 
<dd>Persistent Event Log</dd> 
<dt>NVME_LOG_LID_LBA_STATUS</dt> 
<dd>LBA Status Information</dd> 
<dt>NVME_LOG_LID_ENDURANCE_GRP_EVT</dt> 
<dd>Endurance Group Event Aggregate</dd> 
<dt>NVME_LOG_LID_MEDIA_UNIT_STATUS</dt> 
<dd>Media Unit Status</dd> 
<dt>NVME_LOG_LID_SUPPORTED_CAP_CONFIG_LIST</dt> 
<dd>Supported Capacity Configuration Lis</dd> 
<dt>NVME_LOG_LID_FID_SUPPORTED_EFFECTS</dt> 
<dd>Feature Identifiers Supported and Effects</dd> 
<dt>NVME_LOG_LID_MI_CMD_SUPPORTED_EFFECTS</dt> 
<dd>NVMe-MI Commands Supported and Effects</dd> 
<dt>NVME_LOG_LID_CMD_AND_FEAT_LOCKDOWN</dt> 
<dd>Command and Feature Lockdown</dd> 
<dt>NVME_LOG_LID_BOOT_PARTITION</dt> 
<dd>Boot Partition</dd> 
<dt>NVME_LOG_LID_ROTATIONAL_MEDIA_INFO</dt> 
<dd>Rotational Media Information</dd> 
<dt>NVME_LOG_LID_DISPERSED_NS_PARTICIPATING_NSS</dt> 
<dd>Dispersed Namespace Participating NVM Subsystems</dd> 
<dt>NVME_LOG_LID_MGMT_ADDR_LIST</dt> 
<dd>Management Address List</dd> 
<dt>NVME_LOG_LID_PHY_RX_EOM</dt> 
<dd>Physical Interface Receiver Eye Opening Measurement</dd> 
<dt>NVME_LOG_LID_REACHABILITY_GROUPS</dt> 
<dd>Reachability Groups</dd> 
<dt>NVME_LOG_LID_REACHABILITY_ASSOCIATIONS</dt> 
<dd>Reachability Associations</dd> 
<dt>NVME_LOG_LID_CHANGED_ALLOC_NS_LIST</dt> 
<dd>Changed Allocated Namespace List</dd> 
<dt>NVME_LOG_LID_FDP_CONFIGS</dt> 
<dd>FDP Configurations</dd> 
<dt>NVME_LOG_LID_FDP_RUH_USAGE</dt> 
<dd>Reclaim Unit Handle Usage</dd> 
<dt>NVME_LOG_LID_FDP_STATS</dt> 
<dd>FDP Statistics</dd> 
<dt>NVME_LOG_LID_FDP_EVENTS</dt> 
<dd>FDP Events</dd> 
<dt>NVME_LOG_LID_DISCOVER</dt> 
<dd>Discovery</dd> 
<dt>NVME_LOG_LID_HOST_DISCOVER</dt> 
<dd>Host Discovery</dd> 
<dt>NVME_LOG_LID_AVE_DISCOVER</dt> 
<dd>AVE Discovery</dd> 
<dt>NVME_LOG_LID_PULL_MODEL_DDC_REQ</dt> 
<dd>Pull Model DDC Request</dd> 
<dt>NVME_LOG_LID_RESERVATION</dt> 
<dd>Reservation Notification</dd> 
<dt>NVME_LOG_LID_SANITIZE</dt> 
<dd>Sanitize Status</dd> 
<dt>NVME_LOG_LID_ZNS_CHANGED_ZONES</dt> 
<dd>Changed Zone List</dd>
</dl>
