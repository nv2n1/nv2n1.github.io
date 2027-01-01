---
title: "nvme_id_ctrl_frmw(2)"
name: "nvme_id_ctrl_frmw"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_frmw/"
description: "enum nvme_id_ctrl_frmw – Flags and values indicates capabilities regarding firmware updates from &struct nvme_id_ctrl.frmw."
---

<p>enum nvme_id_ctrl_frmw – Flags and values indicates capabilities regarding firmware updates from &amp;struct nvme_id_ctrl.frmw.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_frmw { NVME_CTRL_FRMW_1ST_RO , NVME_CTRL_FRMW_NR_SLOTS , NVME_CTRL_FRMW_FW_ACT_NO_RESET , NVME_CTRL_FRMW_MP_UP_DETECTION</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_FRMW_1ST_RO</dt> 
<dd>If set, the first firmware slot is readonly</dd> 
<dt>NVME_CTRL_FRMW_NR_SLOTS</dt> 
<dd>Mask to get the value of the number of firmware slots that the controller supports.</dd> 
<dt>NVME_CTRL_FRMW_FW_ACT_NO_RESET</dt> 
<dd>If set, the controller supports firmware activation without a reset.</dd> 
<dt>NVME_CTRL_FRMW_MP_UP_DETECTION</dt> 
<dd>If set, the controller is able to detect overlapping firmware/boot partition image update.</dd>
</dl>
