---
title: "nvme_mi_ccs(2)"
name: "nvme_mi_ccs"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_ccs/"
description: "enum nvme_mi_ccs – Get State Control Primitive Success Response Fields – Control Primitive Specific Response"
---

<p>enum nvme_mi_ccs – Get State Control Primitive Success Response Fields - Control Primitive Specific Response</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_ccs { NVME_MI_CCS_RDY , NVME_MI_CCS_CFS , NVME_MI_CCS_SHST , NVME_MI_CCS_NSSRO , NVME_MI_CCS_CECO , NVME_MI_CCS_NAC , NVME_MI_CCS_FA , NVME_MI_CCS_CSTS , NVME_MI_CCS_CTEMP , NVME_MI_CCS_PDLU , NVME_MI_CCS_SPARE , NVME_MI_CCS_CCWARN</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_CCS_RDY</dt> 
<dd>Ready</dd> 
<dt>NVME_MI_CCS_CFS</dt> 
<dd>Controller Fatal Status</dd> 
<dt>NVME_MI_CCS_SHST</dt> 
<dd>Shutdown Status</dd> 
<dt>NVME_MI_CCS_NSSRO</dt> 
<dd>NVM Subsystem Reset Occurred</dd> 
<dt>NVME_MI_CCS_CECO</dt> 
<dd>Controller Enable Change Occurred</dd> 
<dt>NVME_MI_CCS_NAC</dt> 
<dd>Namespace Attribute Changed</dd> 
<dt>NVME_MI_CCS_FA</dt> 
<dd>Firmware Activated</dd> 
<dt>NVME_MI_CCS_CSTS</dt> 
<dd>Controller Status Change</dd> 
<dt>NVME_MI_CCS_CTEMP</dt> 
<dd>Composite Temperature Change</dd> 
<dt>NVME_MI_CCS_PDLU</dt> 
<dd>Percentage Used</dd> 
<dt>NVME_MI_CCS_SPARE</dt> 
<dd>Available Spare</dd> 
<dt>NVME_MI_CCS_CCWARN</dt> 
<dd>Critical Warning</dd>
</dl>
