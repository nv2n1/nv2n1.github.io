---
title: "nvme_constants(2)"
name: "nvme_constants"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_constants/"
description: "enum nvme_constants – A place to stash various constant nvme values"
---

<p>enum nvme_constants – A place to stash various constant nvme values</p> <h2>SYNOPSIS</h2>
<p>enum nvme_constants { NVME_NSID_ALL , NVME_NSID_NONE , NVME_UUID_NONE , NVME_CNTLID_NONE , NVME_CNSSPECID_NONE , NVME_LOG_LSP_NONE , NVME_LOG_LSI_NONE , NVME_LOG_LPO_NONE , NVME_IDENTIFY_DATA_SIZE , NVME_LOG_SUPPORTED_LOG_PAGES_MAX , NVME_ID_NVMSET_LIST_MAX , NVME_ID_UUID_LIST_MAX , NVME_ID_CTRL_LIST_MAX , NVME_ID_NS_LIST_MAX , NVME_ID_SECONDARY_CTRL_MAX , NVME_ID_DOMAIN_LIST_MAX , NVME_ID_ENDURANCE_GROUP_LIST_MAX , NVME_ID_ND_DESCRIPTOR_MAX , NVME_FEAT_LBA_RANGE_MAX , NVME_LOG_ST_MAX_RESULTS , NVME_LOG_TELEM_BLOCK_SIZE , NVME_LOG_FID_SUPPORTED_EFFECTS_MAX , NVME_LOG_MI_CMD_SUPPORTED_EFFECTS_MAX , NVME_LOG_MI_CMD_SUPPORTED_EFFECTS_RESERVED , NVME_DSM_MAX_RANGES , NVME_NQN_LENGTH , NVMF_TRADDR_SIZE , NVMF_TSAS_SIZE , NVME_ZNS_CHANGED_ZONES_MAX , NVME_STREAM_ID_MAX</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_NSID_ALL</dt> 
<dd>A broadcast value that is used to specify all namespaces</dd> 
<dt>NVME_NSID_NONE</dt> 
<dd>The invalid namespace id, for when the nsid parameter is not used in a command</dd> 
<dt>NVME_UUID_NONE</dt> 
<dd>Use to omit a uuid command parameter</dd> 
<dt>NVME_CNTLID_NONE</dt> 
<dd>Use to omit a cntlid command parameter</dd> 
<dt>NVME_CNSSPECID_NONE</dt> 
<dd>Use to omit a cns_specific_id command parameter</dd> 
<dt>NVME_LOG_LSP_NONE</dt> 
<dd>Use to omit a log lsp command parameter</dd> 
<dt>NVME_LOG_LSI_NONE</dt> 
<dd>Use to omit a log lsi command parameter</dd> 
<dt>NVME_LOG_LPO_NONE</dt> 
<dd>Use to omit a log lpo command parameter</dd> 
<dt>NVME_IDENTIFY_DATA_SIZE</dt> 
<dd>The transfer size for nvme identify commands</dd> 
<dt>NVME_LOG_SUPPORTED_LOG_PAGES_MAX</dt> 
<dd>The largest possible index in the supported log pages log.</dd> 
<dt>NVME_ID_NVMSET_LIST_MAX</dt> 
<dd>The largest possible nvmset index in identify nvmeset</dd> 
<dt>NVME_ID_UUID_LIST_MAX</dt> 
<dd>The largest possible uuid index in identify uuid list</dd> 
<dt>NVME_ID_CTRL_LIST_MAX</dt> 
<dd>The largest possible controller index in identify controller list</dd> 
<dt>NVME_ID_NS_LIST_MAX</dt> 
<dd>The largest possible namespace index in identify namespace list</dd> 
<dt>NVME_ID_SECONDARY_CTRL_MAX</dt> 
<dd>The largest possible secondary controller index in identify secondary controller</dd> 
<dt>NVME_ID_DOMAIN_LIST_MAX</dt> 
<dd>The largest possible domain index in the in domain list</dd> 
<dt>NVME_ID_ENDURANCE_GROUP_LIST_MAX</dt> 
<dd>The largest possible endurance group index in the endurance group list</dd> 
<dt>NVME_ID_ND_DESCRIPTOR_MAX</dt> 
<dd>The largest possible namespace granularity index in the namespace granularity descriptor list</dd> 
<dt>NVME_FEAT_LBA_RANGE_MAX</dt> 
<dd>The largest possible LBA range index in feature lba range type</dd> 
<dt>NVME_LOG_ST_MAX_RESULTS</dt> 
<dd>The largest possible self test result index in the device self test log</dd> 
<dt>NVME_LOG_TELEM_BLOCK_SIZE</dt> 
<dd>Specification defined size of Telemetry Data Blocks</dd> 
<dt>NVME_LOG_FID_SUPPORTED_EFFECTS_MAX</dt> 
<dd>The largest possible FID index in the feature identifiers effects log.</dd> 
<dt>NVME_LOG_MI_CMD_SUPPORTED_EFFECTS_MAX</dt> 
<dd>The largest possible MI Command index in the MI Command effects log.</dd> 
<dt>NVME_LOG_MI_CMD_SUPPORTED_EFFECTS_RESERVED</dt> 
<dd>The reserved space in the MI Command effects log.</dd> 
<dt>NVME_DSM_MAX_RANGES</dt> 
<dd>The largest possible range index in a data-set management command</dd> 
<dt>NVME_NQN_LENGTH</dt> 
<dd>Max length for NVMe Qualified Name</dd> 
<dt>NVMF_TRADDR_SIZE</dt> 
<dd>Max Transport Address size</dd> 
<dt>NVMF_TSAS_SIZE</dt> 
<dd>Max Transport Specific Address Subtype size</dd> 
<dt>NVME_ZNS_CHANGED_ZONES_MAX</dt> 
<dd>Max number of zones in the changed zones log page</dd> 
<dt>NVME_STREAM_ID_MAX</dt> 
<dd>Max number of stream IDs</dd>
</dl>
