---
title: "nvme_lm_migration_recv_fields(2)"
name: "nvme_lm_migration_recv_fields"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_migration_recv_fields/"
description: "enum nvme_lm_migration_recv_fields – Migration Receive command fields"
---

<p>enum nvme_lm_migration_recv_fields – Migration Receive command fields</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lm_migration_recv_fields { NVME_LM_MIGRATION_RECV_MOS_SHIFT , NVME_LM_MIGRATION_RECV_MOS_MASK , NVME_LM_MIGRATION_RECV_SEL_SHIFT , NVME_LM_MIGRATION_RECV_SEL_MASK , NVME_LM_SEL_GET_CONTROLLER_STATE , NVME_LM_MIGRATION_RECV_UIDX_SHIFT , NVME_LM_MIGRATION_RECV_UIDX_MASK , NVME_LM_GET_CONTROLLER_STATE_CSVI_SHIFT , NVME_LM_GET_CONTROLLER_STATE_CSVI_MASK , NVME_LM_GET_CONTROLLER_STATE_CSUIDXP_SHIFT , NVME_LM_GET_CONTROLLER_STATE_CSUIDXP_MASK , NVME_LM_GET_CONTROLLER_STATE_CSUUIDI_SHIFT , NVME_LM_GET_CONTROLLER_STATE_CSUUIDI_MASK , NVME_LM_GET_CONTROLLER_STATE_CNTLID_SHIFT , NVME_LM_GET_CONTROLLER_STATE_CNTLID_MASK , NVME_LM_GET_CONTROLLER_STATE_CSUP</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LM_MIGRATION_RECV_MOS_SHIFT</dt> 
<dd>Shift amount to set Management Specific Operation (MOS) field</dd> 
<dt>NVME_LM_MIGRATION_RECV_MOS_MASK</dt> 
<dd>Mask to set MOS field</dd> 
<dt>NVME_LM_MIGRATION_RECV_SEL_SHIFT</dt> 
<dd>Shift amount to set Select (SEL) field</dd> 
<dt>NVME_LM_MIGRATION_RECV_SEL_MASK</dt> 
<dd>Mask to set SEL field</dd> 
<dt>NVME_LM_SEL_GET_CONTROLLER_STATE</dt> 
<dd>Get Controller State select option</dd> 
<dt>NVME_LM_MIGRATION_RECV_UIDX_SHIFT</dt> 
<dd>Shift to set UUID Index (UIDX)</dd> 
<dt>NVME_LM_MIGRATION_RECV_UIDX_MASK</dt> 
<dd>Mask to set UIDX</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSVI_SHIFT</dt> 
<dd>Shift amount to set Controller State Version Index (CSVI) relative to MOS</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSVI_MASK</dt> 
<dd>Mask to set CSVI relative to MOS</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSUIDXP_SHIFT</dt> 
<dd>Shift amount to set Controller State UUID Index Parameter (CSUIDXP)</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSUIDXP_MASK</dt> 
<dd>Mask to set CSUIDXP</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSUUIDI_SHIFT</dt> 
<dd>Shift amount to set Controller State UUID Index (CSUUIDI)</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSUUIDI_MASK</dt> 
<dd>Mask to set CSUUIDI</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CNTLID_SHIFT</dt> 
<dd>Shift amount to set Controller ID (CNTLID)</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CNTLID_MASK</dt> 
<dd>Mask to set CNTLID</dd> 
<dt>NVME_LM_GET_CONTROLLER_STATE_CSUP</dt> 
<dd>Controller Suspended</dd>
</dl>
