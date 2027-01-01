---
title: "nvme_fid_supported_effects(2)"
name: "nvme_fid_supported_effects"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fid_supported_effects/"
description: "enum nvme_fid_supported_effects – FID Supported and Effects Data Structure definitions"
---

<p>enum nvme_fid_supported_effects – FID Supported and Effects Data Structure definitions</p> <h2>SYNOPSIS</h2>
<p>enum nvme_fid_supported_effects { NVME_FID_SUPPORTED_EFFECTS_FSUPP , NVME_FID_SUPPORTED_EFFECTS_UDCC , NVME_FID_SUPPORTED_EFFECTS_NCC , NVME_FID_SUPPORTED_EFFECTS_NIC , NVME_FID_SUPPORTED_EFFECTS_CCC , NVME_FID_SUPPORTED_EFFECTS_UUID_SEL , NVME_FID_SUPPORTED_EFFECTS_SCOPE_SHIFT , NVME_FID_SUPPORTED_EFFECTS_SCOPE_MASK , NVME_FID_SUPPORTED_EFFECTS_SCOPE_NS , NVME_FID_SUPPORTED_EFFECTS_SCOPE_CTRL , NVME_FID_SUPPORTED_EFFECTS_SCOPE_NVM_SET , NVME_FID_SUPPORTED_EFFECTS_SCOPE_ENDGRP , NVME_FID_SUPPORTED_EFFECTS_SCOPE_DOMAIN , NVME_FID_SUPPORTED_EFFECTS_SCOPE_NSS , NVME_FID_SUPPORTED_EFFECTS_CDQSCP</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_FID_SUPPORTED_EFFECTS_FSUPP</dt> 
<dd>FID Supported</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_UDCC</dt> 
<dd>User Data Content Change</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_NCC</dt> 
<dd>Namespace Capability Change</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_NIC</dt> 
<dd>Namespace Inventory Change</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_CCC</dt> 
<dd>Controller Capability Change</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_UUID_SEL</dt> 
<dd>UUID Selection Supported</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_SHIFT</dt> 
<dd>FID Scope Shift</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_MASK</dt> 
<dd>FID Scope Mask</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_NS</dt> 
<dd>Namespace Scope</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_CTRL</dt> 
<dd>Controller Scope</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_NVM_SET</dt> 
<dd>NVM Set Scope</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_ENDGRP</dt> 
<dd>Endurance Group Scope</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_DOMAIN</dt> 
<dd>Domain Scope</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_SCOPE_NSS</dt> 
<dd>NVM Subsystem Scope</dd> 
<dt>NVME_FID_SUPPORTED_EFFECTS_CDQSCP</dt> 
<dd>Controller Data Queue</dd>
</dl>
