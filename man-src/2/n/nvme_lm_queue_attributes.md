---
title: "nvme_lm_queue_attributes(2)"
name: "nvme_lm_queue_attributes"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lm_queue_attributes/"
description: "enum nvme_lm_queue_attributes – I/O Submission and I/O Completion Queue Attributes"
---

<p>enum nvme_lm_queue_attributes – I/O Submission and I/O Completion Queue Attributes</p> <h2>SYNOPSIS</h2>
<p>enum nvme_lm_queue_attributes { NVME_LM_IOSQPC_MASK , NVME_LM_IOSQPC_SHIFT , NVME_LM_IOSQPRIO_MASK , NVME_LM_IOSQPRIO_SHIFT , NVME_LM_IOCQPC_MASK , NVME_LM_IOCQPC_SHIFT , NVME_LM_IOCQIEN_MASK , NVME_LM_IOCQIEN_SHIFT , NVME_LM_S0PT_MASK , NVME_LM_S0PT_SHIFT , NVME_LM_IOCQIV_MASK , NVME_LM_IOCQIV_SHIFT</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_LM_IOSQPC_MASK</dt> 
<dd>Mask to get the Physically Contiguous (PC) bit for this I/O submission queue.</dd> 
<dt>NVME_LM_IOSQPC_SHIFT</dt> 
<dd>Shift to get the PC bit for this I/O submission queue</dd> 
<dt>NVME_LM_IOSQPRIO_MASK</dt> 
<dd>Mask to get the Priority for this I/O submission queue.</dd> 
<dt>NVME_LM_IOSQPRIO_SHIFT</dt> 
<dd>Shift to get the Priority for this I/O submission queue.</dd> 
<dt>NVME_LM_IOCQPC_MASK</dt> 
<dd>Mask to get the Physicaly Contiguous (PC) bit for this I/O completion queue.</dd> 
<dt>NVME_LM_IOCQPC_SHIFT</dt> 
<dd>Shift to get the PC bit for this I/O completion queue.</dd> 
<dt>NVME_LM_IOCQIEN_MASK</dt> 
<dd>Mask to get the Interrupts Enabled bit for this I/O completion queue</dd> 
<dt>NVME_LM_IOCQIEN_SHIFT</dt> 
<dd>Shift to get the Interrupts Enabled bit for this I/O completion</dd> 
<dt>NVME_LM_S0PT_MASK</dt> 
<dd>Mask to get the value of the Phase Tag bit for Slot 0 of this I/O completion queue.</dd> 
<dt>NVME_LM_S0PT_SHIFT</dt> 
<dd>Shift to get the value of the Phase Tag bit for Slot 0 of this I/O completion queue.</dd> 
<dt>NVME_LM_IOCQIV_MASK</dt> 
<dd>Mask to get the Interrupt Vector (IV) for this I/O completion queue.</dd> 
<dt>NVME_LM_IOCQIV_SHIFT</dt> 
<dd>Shift to get the IV for this I/O completion queue.</dd>
</dl>
