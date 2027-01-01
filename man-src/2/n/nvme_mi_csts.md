---
title: "nvme_mi_csts(2)"
name: "nvme_mi_csts"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_csts/"
description: "enum nvme_mi_csts – Controller Health Data Structure (CHDS) – Controller Status (CSTS)"
---

<p>enum nvme_mi_csts – Controller Health Data Structure (CHDS) - Controller Status (CSTS)</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_csts { NVME_MI_CSTS_RDY , NVME_MI_CSTS_CFS , NVME_MI_CSTS_SHST , NVME_MI_CSTS_NSSRO , NVME_MI_CSTS_CECO , NVME_MI_CSTS_NAC , NVME_MI_CSTS_FA</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_CSTS_RDY</dt> 
<dd>Ready</dd> 
<dt>NVME_MI_CSTS_CFS</dt> 
<dd>Controller Fatal Status</dd> 
<dt>NVME_MI_CSTS_SHST</dt> 
<dd>Shutdown Status</dd> 
<dt>NVME_MI_CSTS_NSSRO</dt> 
<dd>NVM Subsystem Reset Occurred</dd> 
<dt>NVME_MI_CSTS_CECO</dt> 
<dd>Controller Enable Change Occurred</dd> 
<dt>NVME_MI_CSTS_NAC</dt> 
<dd>Namespace Attribute Changed</dd> 
<dt>NVME_MI_CSTS_FA</dt> 
<dd>Firmware Activated</dd>
</dl>
