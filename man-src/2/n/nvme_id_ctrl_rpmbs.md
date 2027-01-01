---
title: "nvme_id_ctrl_rpmbs(2)"
name: "nvme_id_ctrl_rpmbs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_rpmbs/"
description: "enum nvme_id_ctrl_rpmbs – This field indicates if the controller supports one or more Replay Protected Memory Blocks, from &struct nvme_id_ctrl.rpmbs."
---

<p>enum nvme_id_ctrl_rpmbs – This field indicates if the controller supports one or more Replay Protected Memory Blocks, from &amp;struct nvme_id_ctrl.rpmbs.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_rpmbs { NVME_CTRL_RPMBS_NR_UNITS , NVME_CTRL_RPMBS_AUTH_METHOD , NVME_CTRL_RPMBS_TOTAL_SIZE , NVME_CTRL_RPMBS_ACCESS_SIZE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_RPMBS_NR_UNITS</dt> 
<dd>Mask to get the value of the Number of RPMB Units</dd> 
<dt>NVME_CTRL_RPMBS_AUTH_METHOD</dt> 
<dd>Mask to get the value of the Authentication Method</dd> 
<dt>NVME_CTRL_RPMBS_TOTAL_SIZE</dt> 
<dd>Mask to get the value of Total Size</dd> 
<dt>NVME_CTRL_RPMBS_ACCESS_SIZE</dt> 
<dd>Mask to get the value of Access Size</dd>
</dl>
