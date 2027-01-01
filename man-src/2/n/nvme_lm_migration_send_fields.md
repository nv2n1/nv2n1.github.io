---
title: "nvme_lm_migration_send_fields(2)"
name: "nvme_lm_migration_send_fields"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_migration_send_fields/"
description: "enum nvme_lm_migration_send_fields – Migration Send command fields"
---

<p>enum nvme_lm_migration_send_fields – Migration Send command fields</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lm_migration_send_fields { NVME_LM_MIGRATION_SEND_MOS_SHIFT , NVME_LM_MIGRATION_SEND_MOS_MASK , NVME_LM_MIGRATION_SEND_SEL_SHIFT , NVME_LM_MIGRATION_SEND_SEL_MASK , NVME_LM_SEL_SUSPEND , NVME_LM_SEL_RESUME , NVME_LM_SEL_SET_CONTROLLER_STATE , NVME_LM_MIGRATION_SEND_UIDX_SHIFT , NVME_LM_MIGRATION_SEND_UIDX_MASK , NVME_LM_DUDMQ , NVME_LM_STYPE_SHIFT , NVME_LM_STYPE_MASK , NVME_LM_STYPE_SUSPEND_NOTIFICATION , NVME_LM_STYPE_SUSPEND , NVME_LM_SUSPEND_CNTLID_SHIFT , NVME_LM_SUSPEND_CNTLID_MASK , NVME_LM_RESUME_CNTLID_SHIFT , NVME_LM_RESUME_CNTLID_MASK , NVME_LM_SEQIND_SHIFT , NVME_LM_SEQIND_MASK , NVME_LM_SEQIND_NOT_FIRST_NOT_LAST , NVME_LM_SEQIND_FIRST , NVME_LM_SEQIND_LAST , NVME_LM_SEQIND_ENTIRE , NVME_LM_SET_CONTROLLER_STATE_CSUUIDI_SHIFT , NVME_LM_SET_CONTROLLER_STATE_CSUUIDI_MASK , NVME_LM_SET_CONTROLLER_STATE_CSVI_SHIFT , NVME_LM_SET_CONTROLLER_STATE_CSVI_MASK , NVME_LM_SET_CONTROLLER_STATE_CNTLID_SHIFT , NVME_LM_SET_CONTROLLER_STATE_CNTLID_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LM_MIGRATION_SEND_MOS_SHIFT</dt> 
<dd>Shift to set Management Operation Specific (MOS) field</dd> 
<dt>NVME_LM_MIGRATION_SEND_MOS_MASK</dt> 
<dd>Mask to set MOS field</dd> 
<dt>NVME_LM_MIGRATION_SEND_SEL_SHIFT</dt> 
<dd>Shift amount to set Select (SEL) field</dd> 
<dt>NVME_LM_MIGRATION_SEND_SEL_MASK</dt> 
<dd>Mask to set SEL field</dd> 
<dt>NVME_LM_SEL_SUSPEND</dt> 
<dd>Migration Send - Suspend</dd> 
<dt>NVME_LM_SEL_RESUME</dt> 
<dd>Migration Send - Resume</dd> 
<dt>NVME_LM_SEL_SET_CONTROLLER_STATE</dt> 
<dd>Migration Send - Set Controller State</dd> 
<dt>NVME_LM_MIGRATION_SEND_UIDX_SHIFT</dt> 
<dd>Shift to set UUID Index (UIDX)</dd> 
<dt>NVME_LM_MIGRATION_SEND_UIDX_MASK</dt> 
<dd>Mask to set UIDX</dd> 
<dt>NVME_LM_DUDMQ</dt> 
<dd>Delete User Data Migration Queue</dd> 
<dt>NVME_LM_STYPE_SHIFT</dt> 
<dd>Shift amount to set Suspend Type (STYPE)</dd> 
<dt>NVME_LM_STYPE_MASK</dt> 
<dd>Mask to set STYPE</dd> 
<dt>NVME_LM_STYPE_SUSPEND_NOTIFICATION</dt> 
<dd>Suspend Notification - The specified controller is going to be suspended in the future with a subsequent Migration Send command</dd> 
<dt>NVME_LM_STYPE_SUSPEND</dt> 
<dd>Suspend - Suspend the controller</dd> 
<dt>NVME_LM_SUSPEND_CNTLID_SHIFT</dt> 
<dd>Shift amount to set Controller ID (CNTLID) when SEL is Suspend</dd> 
<dt>NVME_LM_SUSPEND_CNTLID_MASK</dt> 
<dd>Mask to set CNTLID with SEL Suspend</dd> 
<dt>NVME_LM_RESUME_CNTLID_SHIFT</dt> 
<dd>Shift amount to set Controller ID (CNTLID) when SEL is Resume</dd> 
<dt>NVME_LM_RESUME_CNTLID_MASK</dt> 
<dd>Mask to set CNTLID when SEL is Resume</dd> 
<dt>NVME_LM_SEQIND_SHIFT</dt> 
<dd>Shift amount to set Sequence Indicator (SEQIND) field relative to MOS</dd> 
<dt>NVME_LM_SEQIND_MASK</dt> 
<dd>Mask to set SEQIND field relative to MOS</dd> 
<dt>NVME_LM_SEQIND_NOT_FIRST_NOT_LAST</dt> 
<dd>This command is not the first or last of a sequence of two or more Migration Send commands with this management operation used to transfer the controller state from host to controller</dd> 
<dt>NVME_LM_SEQIND_FIRST</dt> 
<dd>This command is the first of a sequence of two or more Migration Send commands</dd> 
<dt>NVME_LM_SEQIND_LAST</dt> 
<dd>This command is the last command of a sequence of two or more Migration Send commands</dd> 
<dt>NVME_LM_SEQIND_ENTIRE</dt> 
<dd>This Migration Send command is the only command and contains the entire controller state for this management operation</dd> 
<dt>NVME_LM_SET_CONTROLLER_STATE_CSUUIDI_SHIFT</dt> 
<dd>Shift amount to set Controller State UUID Index (CSUUIDI)</dd> 
<dt>NVME_LM_SET_CONTROLLER_STATE_CSUUIDI_MASK</dt> 
<dd>Mask to set CSUUIDI</dd> 
<dt>NVME_LM_SET_CONTROLLER_STATE_CSVI_SHIFT</dt> 
<dd>Shift amount to set Controller State Version Index (CSVI)</dd> 
<dt>NVME_LM_SET_CONTROLLER_STATE_CSVI_MASK</dt> 
<dd>Mask to set CSVI</dd> 
<dt>NVME_LM_SET_CONTROLLER_STATE_CNTLID_SHIFT</dt> 
<dd>Shift amount to set Controller ID (CNTLID) when SEL is Set Controller State</dd> 
<dt>NVME_LM_SET_CONTROLLER_STATE_CNTLID_MASK</dt> 
<dd>Mask to set CNTLID when SEL is Set Controller State</dd>
</dl>
