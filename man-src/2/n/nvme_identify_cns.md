---
title: "nvme_identify_cns(2)"
name: "nvme_identify_cns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_identify_cns/"
description: "enum nvme_identify_cns – Identify – CNS Values"
---

<p>enum nvme_identify_cns – Identify - CNS Values</p> <h2>SYNOPSIS</h2>
<p>enum nvme_identify_cns { NVME_IDENTIFY_CNS_NS , NVME_IDENTIFY_CNS_CTRL , NVME_IDENTIFY_CNS_NS_ACTIVE_LIST , NVME_IDENTIFY_CNS_NS_DESC_LIST , NVME_IDENTIFY_CNS_NVMSET_LIST , NVME_IDENTIFY_CNS_CSI_NS , NVME_IDENTIFY_CNS_CSI_CTRL , NVME_IDENTIFY_CNS_CSI_NS_ACTIVE_LIST , NVME_IDENTIFY_CNS_CSI_INDEPENDENT_ID_NS , NVME_IDENTIFY_CNS_NS_USER_DATA_FORMAT , NVME_IDENTIFY_CNS_CSI_NS_USER_DATA_FORMAT , NVME_IDENTIFY_CNS_ALLOCATED_NS_LIST , NVME_IDENTIFY_CNS_ALLOCATED_NS , NVME_IDENTIFY_CNS_NS_CTRL_LIST , NVME_IDENTIFY_CNS_CTRL_LIST , NVME_IDENTIFY_CNS_PRIMARY_CTRL_CAP , NVME_IDENTIFY_CNS_SECONDARY_CTRL_LIST , NVME_IDENTIFY_CNS_NS_GRANULARITY , NVME_IDENTIFY_CNS_UUID_LIST , NVME_IDENTIFY_CNS_DOMAIN_LIST , NVME_IDENTIFY_CNS_ENDURANCE_GROUP_ID , NVME_IDENTIFY_CNS_CSI_ALLOCATED_NS_LIST , NVME_IDENTIFY_CNS_CSI_ID_NS_DATA_STRUCTURE , NVME_IDENTIFY_CNS_COMMAND_SET_STRUCTURE , NVME_IDENTIFY_CNS_UNDERLYING_NS_LIST , NVME_IDENTIFY_CNS_PORTS_LIST , NVME_IDENTIFY_CNS_IOCS_IND_ID_ALLOC_NS , NVME_IDENTIFY_CNS_SUPPORTED_CTRL_STATE_FORMATS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_IDENTIFY_CNS_NS</dt> 
<dd>Identify Namespace data structure</dd> 
<dt>NVME_IDENTIFY_CNS_CTRL</dt> 
<dd>Identify Controller data structure</dd> 
<dt>NVME_IDENTIFY_CNS_NS_ACTIVE_LIST</dt> 
<dd>Active Namespace ID list</dd> 
<dt>NVME_IDENTIFY_CNS_NS_DESC_LIST</dt> 
<dd>Namespace Identification Descriptor list</dd> 
<dt>NVME_IDENTIFY_CNS_NVMSET_LIST</dt> 
<dd>NVM Set List</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_NS</dt> 
<dd>I/O Command Set specific Identify Namespace data structure</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_CTRL</dt> 
<dd>I/O Command Set specific Identify Controller data structure</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_NS_ACTIVE_LIST</dt> 
<dd>Active Namespace ID list associated with the specified I/O Command Set</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_INDEPENDENT_ID_NS</dt> 
<dd>I/O Command Set Independent Identify</dd> 
<dt>NVME_IDENTIFY_CNS_NS_USER_DATA_FORMAT</dt> 
<dd>Namespace user data format</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_NS_USER_DATA_FORMAT</dt> 
<dd>I/O Command Set specific user data format Namespace data structure</dd> 
<dt>NVME_IDENTIFY_CNS_ALLOCATED_NS_LIST</dt> 
<dd>Allocated Namespace ID list</dd> 
<dt>NVME_IDENTIFY_CNS_ALLOCATED_NS</dt> 
<dd>Identify Namespace data structure for the specified allocated NSID</dd> 
<dt>NVME_IDENTIFY_CNS_NS_CTRL_LIST</dt> 
<dd>Controller List of controllers attached to the specified NSID</dd> 
<dt>NVME_IDENTIFY_CNS_CTRL_LIST</dt> 
<dd>Controller List of controllers that exist in the NVM subsystem</dd> 
<dt>NVME_IDENTIFY_CNS_PRIMARY_CTRL_CAP</dt> 
<dd>Primary Controller Capabilities data structure for the specified primary controller</dd> 
<dt>NVME_IDENTIFY_CNS_SECONDARY_CTRL_LIST</dt> 
<dd>Secondary Controller list of controllers associated with the primary controller processing the command</dd> 
<dt>NVME_IDENTIFY_CNS_NS_GRANULARITY</dt> 
<dd>A Namespace Granularity List</dd> 
<dt>NVME_IDENTIFY_CNS_UUID_LIST</dt> 
<dd>A UUID List</dd> 
<dt>NVME_IDENTIFY_CNS_DOMAIN_LIST</dt> 
<dd>Domain List</dd> 
<dt>NVME_IDENTIFY_CNS_ENDURANCE_GROUP_ID</dt> 
<dd>Endurance Group List</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_ALLOCATED_NS_LIST</dt> 
<dd>I/O Command Set specific Allocated Namespace ID list</dd> 
<dt>NVME_IDENTIFY_CNS_CSI_ID_NS_DATA_STRUCTURE</dt> 
<dd>I/O Command Set specific ID Namespace Data Structure for Allocated Namespace ID</dd> 
<dt>NVME_IDENTIFY_CNS_COMMAND_SET_STRUCTURE</dt> 
<dd>I/O Command Set data structure</dd> 
<dt>NVME_IDENTIFY_CNS_UNDERLYING_NS_LIST</dt> 
<dd>Get Underlying Namespace List</dd> 
<dt>NVME_IDENTIFY_CNS_PORTS_LIST</dt> 
<dd>Get Ports List</dd> 
<dt>NVME_IDENTIFY_CNS_IOCS_IND_ID_ALLOC_NS</dt> 
<dd>I/O Command Set Independent Identify Namespace data structure for the specified allocated NSID</dd> 
<dt>NVME_IDENTIFY_CNS_SUPPORTED_CTRL_STATE_FORMATS</dt> 
<dd>Supported Controller State Formats identifying the supported NVMe Controller State data structures</dd>
</dl>
