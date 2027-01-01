---
title: "nvme_features_id(2)"
name: "nvme_features_id"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_features_id/"
description: "enum nvme_features_id – Features – Feature Identifiers"
---

<p>enum nvme_features_id – Features - Feature Identifiers</p> <h2>SYNOPSIS</h2>
<p>enum nvme_features_id { NVME_FEAT_FID_ARBITRATION , NVME_FEAT_FID_POWER_MGMT , NVME_FEAT_FID_LBA_RANGE , NVME_FEAT_FID_TEMP_THRESH , NVME_FEAT_FID_ERR_RECOVERY , NVME_FEAT_FID_VOLATILE_WC , NVME_FEAT_FID_NUM_QUEUES , NVME_FEAT_FID_IRQ_COALESCE , NVME_FEAT_FID_IRQ_CONFIG , NVME_FEAT_FID_WRITE_ATOMIC , NVME_FEAT_FID_ASYNC_EVENT , NVME_FEAT_FID_AUTO_PST , NVME_FEAT_FID_HOST_MEM_BUF , NVME_FEAT_FID_TIMESTAMP , NVME_FEAT_FID_KATO , NVME_FEAT_FID_HCTM , NVME_FEAT_FID_NOPSC , NVME_FEAT_FID_RRL , NVME_FEAT_FID_PLM_CONFIG , NVME_FEAT_FID_PLM_WINDOW , NVME_FEAT_FID_LBA_STS_INTERVAL , NVME_FEAT_FID_HOST_BEHAVIOR , NVME_FEAT_FID_SANITIZE , NVME_FEAT_FID_ENDURANCE_EVT_CFG , NVME_FEAT_FID_IOCS_PROFILE , NVME_FEAT_FID_SPINUP_CONTROL , NVME_FEAT_FID_POWER_LOSS_SIGNAL , NVME_FEAT_FID_PERF_CHARACTERISTICS , NVME_FEAT_FID_FDP , NVME_FEAT_FID_FDP_EVENTS , NVME_FEAT_FID_NS_ADMIN_LABEL , NVME_FEAT_FID_KEY_VALUE , NVME_FEAT_FID_CTRL_DATA_QUEUE , NVME_FEAT_FID_EMB_MGMT_CTRL_ADDR , NVME_FEAT_FID_HOST_MGMT_AGENT_ADDR , NVME_FEAT_FID_ENH_CTRL_METADATA , NVME_FEAT_FID_CTRL_METADATA , NVME_FEAT_FID_NS_METADATA , NVME_FEAT_FID_SW_PROGRESS , NVME_FEAT_FID_HOST_ID , NVME_FEAT_FID_RESV_MASK , NVME_FEAT_FID_RESV_PERSIST , NVME_FEAT_FID_WRITE_PROTECT , NVME_FEAT_FID_BP_WRITE_PROTECT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FEAT_FID_ARBITRATION</dt> 
<dd>Arbitration</dd> 
<dt>NVME_FEAT_FID_POWER_MGMT</dt> 
<dd>Power Management</dd> 
<dt>NVME_FEAT_FID_LBA_RANGE</dt> 
<dd>LBA Range Type</dd> 
<dt>NVME_FEAT_FID_TEMP_THRESH</dt> 
<dd>Temperature Threshold</dd> 
<dt>NVME_FEAT_FID_ERR_RECOVERY</dt> 
<dd>Error Recovery</dd> 
<dt>NVME_FEAT_FID_VOLATILE_WC</dt> 
<dd>Volatile Write Cache</dd> 
<dt>NVME_FEAT_FID_NUM_QUEUES</dt> 
<dd>Number of Queues</dd> 
<dt>NVME_FEAT_FID_IRQ_COALESCE</dt> 
<dd>Interrupt Coalescing</dd> 
<dt>NVME_FEAT_FID_IRQ_CONFIG</dt> 
<dd>Interrupt Vector Configuration</dd> 
<dt>NVME_FEAT_FID_WRITE_ATOMIC</dt> 
<dd>Write Atomicity Normal</dd> 
<dt>NVME_FEAT_FID_ASYNC_EVENT</dt> 
<dd>Asynchronous Event Configuration</dd> 
<dt>NVME_FEAT_FID_AUTO_PST</dt> 
<dd>Autonomous Power State Transition</dd> 
<dt>NVME_FEAT_FID_HOST_MEM_BUF</dt> 
<dd>Host Memory Buffer</dd> 
<dt>NVME_FEAT_FID_TIMESTAMP</dt> 
<dd>Timestamp</dd> 
<dt>NVME_FEAT_FID_KATO</dt> 
<dd>Keep Alive Timer</dd> 
<dt>NVME_FEAT_FID_HCTM</dt> 
<dd>Host Controlled Thermal Management</dd> 
<dt>NVME_FEAT_FID_NOPSC</dt> 
<dd>Non-Operational Power State Config</dd> 
<dt>NVME_FEAT_FID_RRL</dt> 
<dd>Read Recovery Level Config</dd> 
<dt>NVME_FEAT_FID_PLM_CONFIG</dt> 
<dd>Predictable Latency Mode Config</dd> 
<dt>NVME_FEAT_FID_PLM_WINDOW</dt> 
<dd>Predictable Latency Mode Window</dd> 
<dt>NVME_FEAT_FID_LBA_STS_INTERVAL</dt> 
<dd>LBA Status Information Report Interval</dd> 
<dt>NVME_FEAT_FID_HOST_BEHAVIOR</dt> 
<dd>Host Behavior Support</dd> 
<dt>NVME_FEAT_FID_SANITIZE</dt> 
<dd>Sanitize Config</dd> 
<dt>NVME_FEAT_FID_ENDURANCE_EVT_CFG</dt> 
<dd>Endurance Group Event Configuration</dd> 
<dt>NVME_FEAT_FID_IOCS_PROFILE</dt> 
<dd>I/O Command Set Profile</dd> 
<dt>NVME_FEAT_FID_SPINUP_CONTROL</dt> 
<dd>Spinup Control</dd> 
<dt>NVME_FEAT_FID_POWER_LOSS_SIGNAL</dt> 
<dd>Power Loss Signaling Config</dd> 
<dt>NVME_FEAT_FID_PERF_CHARACTERISTICS</dt> 
<dd>Performance Characteristics</dd> 
<dt>NVME_FEAT_FID_FDP</dt> 
<dd>Flexible Data Placement</dd> 
<dt>NVME_FEAT_FID_FDP_EVENTS</dt> 
<dd>FDP Events</dd> 
<dt>NVME_FEAT_FID_NS_ADMIN_LABEL</dt> 
<dd>Namespace Admin Label</dd> 
<dt>NVME_FEAT_FID_KEY_VALUE</dt> 
<dd>Key Value Configuration</dd> 
<dt>NVME_FEAT_FID_CTRL_DATA_QUEUE</dt> 
<dd>Controller Data Queue</dd> 
<dt>NVME_FEAT_FID_EMB_MGMT_CTRL_ADDR</dt> 
<dd>Embedded Management Controller Address</dd> 
<dt>NVME_FEAT_FID_HOST_MGMT_AGENT_ADDR</dt> 
<dd>Host Management Agent Address</dd> 
<dt>NVME_FEAT_FID_ENH_CTRL_METADATA</dt> 
<dd>Enhanced Controller Metadata</dd> 
<dt>NVME_FEAT_FID_CTRL_METADATA</dt> 
<dd>Controller Metadata</dd> 
<dt>NVME_FEAT_FID_NS_METADATA</dt> 
<dd>Namespace Metadata</dd> 
<dt>NVME_FEAT_FID_SW_PROGRESS</dt> 
<dd>Software Progress Marker</dd> 
<dt>NVME_FEAT_FID_HOST_ID</dt> 
<dd>Host Identifier</dd> 
<dt>NVME_FEAT_FID_RESV_MASK</dt> 
<dd>Reservation Notification Mask</dd> 
<dt>NVME_FEAT_FID_RESV_PERSIST</dt> 
<dd>Reservation Persistence</dd> 
<dt>NVME_FEAT_FID_WRITE_PROTECT</dt> 
<dd>Namespace Write Protection Config</dd> 
<dt>NVME_FEAT_FID_BP_WRITE_PROTECT</dt> 
<dd>Boot Partition Write Protection Config</dd>
</dl>
