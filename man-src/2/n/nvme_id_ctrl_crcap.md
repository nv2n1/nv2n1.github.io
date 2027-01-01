---
title: "nvme_id_ctrl_crcap(2)"
name: "nvme_id_ctrl_crcap"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_crcap/"
description: "enum nvme_id_ctrl_crcap – Power Loss Signaling Information"
---

<p>enum nvme_id_ctrl_crcap – Power Loss Signaling Information</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_crcap { NVME_CTRL_CRCAP_RRSUP_SHIFT , NVME_CTRL_CRCAP_RGIDC_SHIFT , NVME_CTRL_CRCAP_RRSUP_MASK , NVME_CTRL_CRCAP_RGIDC_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_CRCAP_RRSUP_SHIFT</dt> 
<dd>Shift amount to get the Reachability Reporting Supported from the <i>struct nvme_id_ctrl</i>.crcap field.</dd> 
<dt>NVME_CTRL_CRCAP_RGIDC_SHIFT</dt> 
<dd>Shift amount to get the Reachability Group ID Changeable from the <i>struct nvme_id_ctrl</i>.crcap field.</dd> 
<dt>NVME_CTRL_CRCAP_RRSUP_MASK</dt> 
<dd>Mask to get the Reachability Reporting Supported from the <i>struct nvme_id_ctrl</i>.crcap field.</dd> 
<dt>NVME_CTRL_CRCAP_RGIDC_MASK</dt> 
<dd>Mask to get the Reachability Group ID Changeable from the <i>struct nvme_id_ctrl</i>.crcap field.</dd>
</dl>
