---
title: "nvme_lm_cdq_fields(2)"
name: "nvme_lm_cdq_fields"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_cdq_fields/"
description: "enum nvme_lm_cdq_fields – Controller Data Queue command fields"
---

<p>enum nvme_lm_cdq_fields – Controller Data Queue command fields</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lm_cdq_fields { NVME_LM_CDQ_MOS_SHIFT , NVME_LM_CDQ_MOS_MASK , NVME_LM_CDQ_SEL_SHIFT , NVME_LM_CDQ_SEL_MASK , NVME_LM_SEL_CREATE_CDQ , NVME_LM_SEL_DELETE_CDQ , NVME_LM_QT_SHIFT , NVME_LM_QT_MASK , NVME_LM_CQS_SHIFT , NVME_LM_CQS_MASK , NVME_LM_QT_USER_DATA_MIGRATION_QUEUE , NVME_LM_CREATE_CDQ_PC , NVME_LM_CREATE_CDQ_CNTLID_SHIFT , NVME_LM_CREATE_CDQ_CNTLID_MASK , NVME_LM_DELETE_CDQ_CDQID_SHIFT , NVME_LM_DELETE_CDQ_CDQID_MASK , NVME_LM_CREATE_CDQ_CDQID_SHIFT , NVME_LM_CREATE_CDQ_CDQID_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LM_CDQ_MOS_SHIFT</dt> 
<dd>Shift to set Management Operation Specific (MOS) field</dd> 
<dt>NVME_LM_CDQ_MOS_MASK</dt> 
<dd>Mask to set MOS field</dd> 
<dt>NVME_LM_CDQ_SEL_SHIFT</dt> 
<dd>Shift to set Select (SEL) field</dd> 
<dt>NVME_LM_CDQ_SEL_MASK</dt> 
<dd>Mask to set SEL field</dd> 
<dt>NVME_LM_SEL_CREATE_CDQ</dt> 
<dd>Create CDQ select option</dd> 
<dt>NVME_LM_SEL_DELETE_CDQ</dt> 
<dd>Delete CDQ select option</dd> 
<dt>NVME_LM_QT_SHIFT</dt> 
<dd>Shift amount to set Queue Type (QT) field relative to MOS</dd> 
<dt>NVME_LM_QT_MASK</dt> 
<dd>Mask to set QT field relative to MOS</dd> 
<dt>NVME_LM_CQS_SHIFT</dt> 
<dd>Shift amount for Create Queue Specific (CQS) field</dd> 
<dt>NVME_LM_CQS_MASK</dt> 
<dd>Mask to set CQS field</dd> 
<dt>NVME_LM_QT_USER_DATA_MIGRATION_QUEUE</dt> 
<dd>User Data Migration Queue type</dd> 
<dt>NVME_LM_CREATE_CDQ_PC</dt> 
<dd>Physically Contiguous (PC)</dd> 
<dt>NVME_LM_CREATE_CDQ_CNTLID_SHIFT</dt> 
<dd>Shift amount to set CNTLID field relative to MOS</dd> 
<dt>NVME_LM_CREATE_CDQ_CNTLID_MASK</dt> 
<dd>Mask to set CNTLID field relative to MOS</dd> 
<dt>NVME_LM_DELETE_CDQ_CDQID_SHIFT</dt> 
<dd>Shift amount to set CDQID field for deletion</dd> 
<dt>NVME_LM_DELETE_CDQ_CDQID_MASK</dt> 
<dd>Mask to set CDQID field for deletion</dd> 
<dt>NVME_LM_CREATE_CDQ_CDQID_SHIFT</dt> 
<dd>Shift amount to get CDQID field from Create response in completion dword0</dd> 
<dt>NVME_LM_CREATE_CDQ_CDQID_MASK</dt> 
<dd>Mask to get CNTLID field from Create response in completion dword0</dd>
</dl>
