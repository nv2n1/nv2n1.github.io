---
title: "nvme_id_ctrl_plsi(2)"
name: "nvme_id_ctrl_plsi"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_plsi/"
description: "enum nvme_id_ctrl_plsi – Power Loss Signaling Information"
---

<p>enum nvme_id_ctrl_plsi – Power Loss Signaling Information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_plsi { NVME_CTRL_PLSI_PLSEPF_SHIFT , NVME_CTRL_PLSI_PLSFQ_SHIFT , NVME_CTRL_PLSI_PLSEPF_MASK , NVME_CTRL_PLSI_PLSFQ_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_PLSI_PLSEPF_SHIFT</dt> 
<dd>Shift amount to get the PLS Emergency Power Fail from the <i>struct nvme_id_ctrl</i>.plsi field.</dd> 
<dt>NVME_CTRL_PLSI_PLSFQ_SHIFT</dt> 
<dd>Shift amount to get the PLS Forced Quiescence from the <i>struct nvme_id_ctrl</i>.plsi field.</dd> 
<dt>NVME_CTRL_PLSI_PLSEPF_MASK</dt> 
<dd>Mask to get the PLS Emergency Power Fail from the <i>struct nvme_id_ctrl</i>.plsi field.</dd> 
<dt>NVME_CTRL_PLSI_PLSFQ_MASK</dt> 
<dd>Mask to get the PLS Forced Quiescence from the <i>struct nvme_id_ctrl</i>.plsi field.</dd>
</dl>
