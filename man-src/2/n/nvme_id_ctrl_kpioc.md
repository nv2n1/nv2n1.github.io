---
title: "nvme_id_ctrl_kpioc(2)"
name: "nvme_id_ctrl_kpioc"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_id_ctrl_kpioc/"
description: "enum nvme_id_ctrl_kpioc – Key Per I/O Capabilities"
---

<p>enum nvme_id_ctrl_kpioc – Key Per I/O Capabilities</p> <h2>SYNOPSIS</h2>
<p>enum nvme_id_ctrl_kpioc { NVME_CTRL_KPIOC_KPIOS_SHIFT , NVME_CTRL_KPIOC_KPIOSC_SHIFT , NVME_CTRL_KPIOC_KPIOS_MASK , NVME_CTRL_KPIOC_KPIOSC_MASK</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CTRL_KPIOC_KPIOS_SHIFT</dt> 
<dd>Shift amount to get the Key Per I/O Supported from the <i>struct nvme_id_ctrl</i>.kpioc field.</dd> 
<dt>NVME_CTRL_KPIOC_KPIOSC_SHIFT</dt> 
<dd>Shift amount to get the Key Per I/O Scope from the <i>struct nvme_id_ctrl</i>.kpioc field.</dd> 
<dt>NVME_CTRL_KPIOC_KPIOS_MASK</dt> 
<dd>Mask to get the Key Per I/O Supported from the <i>struct nvme_id_ctrl</i>.kpioc field.</dd> 
<dt>NVME_CTRL_KPIOC_KPIOSC_MASK</dt> 
<dd>Mask to get the Key Per I/O Scope from the <i>struct nvme_id_ctrl</i>.kpioc field.</dd>
</dl>
