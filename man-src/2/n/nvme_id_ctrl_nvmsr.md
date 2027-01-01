---
title: "nvme_id_ctrl_nvmsr(2)"
name: "nvme_id_ctrl_nvmsr"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_nvmsr/"
description: "enum nvme_id_ctrl_nvmsr – This field reports information associated with the NVM Subsystem, see &struct nvme_id_ctrl.nvmsr."
---

<p>enum nvme_id_ctrl_nvmsr – This field reports information associated with the NVM Subsystem, see &amp;struct nvme_id_ctrl.nvmsr.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_nvmsr { NVME_CTRL_NVMSR_NVMESD , NVME_CTRL_NVMSR_NVMEE</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_NVMSR_NVMESD</dt> 
<dd>If set, then the NVM Subsystem is part of an NVMe Storage Device; if cleared, then the NVM Subsystem is not part of an NVMe Storage Device.</dd> 
<dt>NVME_CTRL_NVMSR_NVMEE</dt> 
<dd>If set, then the NVM Subsystem is part of an NVMe Enclosure; if cleared, then the NVM Subsystem is not part of an NVMe Enclosure.</dd>
</dl>
