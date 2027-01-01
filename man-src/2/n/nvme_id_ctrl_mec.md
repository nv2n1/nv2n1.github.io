---
title: "nvme_id_ctrl_mec(2)"
name: "nvme_id_ctrl_mec"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_mec/"
description: "enum nvme_id_ctrl_mec – Flags indicating the capabilities of the Management Endpoint in the Controller, &struct nvme_id_ctrl.mec."
---

<p>enum nvme_id_ctrl_mec – Flags indicating the capabilities of the Management Endpoint in the Controller, &amp;struct nvme_id_ctrl.mec.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_mec { NVME_CTRL_MEC_SMBUSME , NVME_CTRL_MEC_PCIEME</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_MEC_SMBUSME</dt> 
<dd>If set, then the NVM Subsystem contains a Management Endpoint on an SMBus/I2C port.</dd> 
<dt>NVME_CTRL_MEC_PCIEME</dt> 
<dd>If set, then the NVM Subsystem contains a Management Endpoint on a PCIe port.</dd>
</dl>
