---
title: "nvme_id_ctrl_ctratt(2)"
name: "nvme_id_ctrl_ctratt"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_ctratt/"
description: "enum nvme_id_ctrl_ctratt – Controller attributes"
---

<p>enum nvme_id_ctrl_ctratt – Controller attributes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_ctratt { NVME_CTRL_CTRATT_128_ID , NVME_CTRL_CTRATT_NON_OP_PSP , NVME_CTRL_CTRATT_NVM_SETS , NVME_CTRL_CTRATT_READ_RECV_LVLS , NVME_CTRL_CTRATT_ENDURANCE_GROUPS , NVME_CTRL_CTRATT_PREDICTABLE_LAT , NVME_CTRL_CTRATT_TBKAS , NVME_CTRL_CTRATT_NAMESPACE_GRANULARITY , NVME_CTRL_CTRATT_SQ_ASSOCIATIONS , NVME_CTRL_CTRATT_UUID_LIST , NVME_CTRL_CTRATT_MDS , NVME_CTRL_CTRATT_FIXED_CAP , NVME_CTRL_CTRATT_VARIABLE_CAP , NVME_CTRL_CTRATT_DEL_ENDURANCE_GROUPS , NVME_CTRL_CTRATT_DEL_NVM_SETS , NVME_CTRL_CTRATT_ELBAS , NVME_CTRL_CTRATT_MEM , NVME_CTRL_CTRATT_HMBR , NVME_CTRL_CTRATT_RHII , NVME_CTRL_CTRATT_FDPS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_CTRATT_128_ID</dt> 
<dd>128-bit Host Identifier supported</dd> 
<dt>NVME_CTRL_CTRATT_NON_OP_PSP</dt> 
<dd>Non-Operational Poser State Permissive Mode supported</dd> 
<dt>NVME_CTRL_CTRATT_NVM_SETS</dt> 
<dd>NVM Sets supported</dd> 
<dt>NVME_CTRL_CTRATT_READ_RECV_LVLS</dt> 
<dd>Read Recovery Levels supported</dd> 
<dt>NVME_CTRL_CTRATT_ENDURANCE_GROUPS</dt> 
<dd>Endurance Groups supported</dd> 
<dt>NVME_CTRL_CTRATT_PREDICTABLE_LAT</dt> 
<dd>Predictable Latency Mode supported</dd> 
<dt>NVME_CTRL_CTRATT_TBKAS</dt> 
<dd>Traffic Based Keep Alive Support</dd> 
<dt>NVME_CTRL_CTRATT_NAMESPACE_GRANULARITY</dt> 
<dd>Namespace Granularity reporting supported</dd> 
<dt>NVME_CTRL_CTRATT_SQ_ASSOCIATIONS</dt> 
<dd>SQ Associations supported</dd> 
<dt>NVME_CTRL_CTRATT_UUID_LIST</dt> 
<dd>UUID List reporting supported</dd> 
<dt>NVME_CTRL_CTRATT_MDS</dt> 
<dd>Multi-Domain Subsystem supported</dd> 
<dt>NVME_CTRL_CTRATT_FIXED_CAP</dt> 
<dd>Fixed Capacity Management supported</dd> 
<dt>NVME_CTRL_CTRATT_VARIABLE_CAP</dt> 
<dd>Variable Capacity Management supported</dd> 
<dt>NVME_CTRL_CTRATT_DEL_ENDURANCE_GROUPS</dt> 
<dd>Delete Endurance Groups supported</dd> 
<dt>NVME_CTRL_CTRATT_DEL_NVM_SETS</dt> 
<dd>Delete NVM Sets supported</dd> 
<dt>NVME_CTRL_CTRATT_ELBAS</dt> 
<dd>Extended LBA Formats supported</dd> 
<dt>NVME_CTRL_CTRATT_MEM</dt> 
<dd>MDTS and Size Limits Exclude Metadata supported</dd> 
<dt>NVME_CTRL_CTRATT_HMBR</dt> 
<dd>HMB Restrict Non-Operational Power State Access</dd> 
<dt>NVME_CTRL_CTRATT_RHII</dt> 
<dd>Reservations and Host Identifier Interaction</dd> 
<dt>NVME_CTRL_CTRATT_FDPS</dt> 
<dd>Flexible Data Placement supported</dd>
</dl>
