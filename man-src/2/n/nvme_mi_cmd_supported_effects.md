---
title: "nvme_mi_cmd_supported_effects(2)"
name: "nvme_mi_cmd_supported_effects"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_cmd_supported_effects/"
description: "enum nvme_mi_cmd_supported_effects – MI Command Supported and Effects Data Structure"
---

<p>enum nvme_mi_cmd_supported_effects – MI Command Supported and Effects Data Structure</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_cmd_supported_effects { NVME_MI_CMD_SUPPORTED_EFFECTS_CSUPP , NVME_MI_CMD_SUPPORTED_EFFECTS_UDCC , NVME_MI_CMD_SUPPORTED_EFFECTS_NCC , NVME_MI_CMD_SUPPORTED_EFFECTS_NIC , NVME_MI_CMD_SUPPORTED_EFFECTS_CCC , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_SHIFT , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_MASK , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_NS , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_CTRL , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_NVM_SET , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_ENDGRP , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_DOMAIN , NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_NSS</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_CSUPP</dt> 
<dd>Command Supported</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_UDCC</dt> 
<dd>User Data Content Change</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_NCC</dt> 
<dd>Namespace Capability Change</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_NIC</dt> 
<dd>Namespace Inventory Change</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_CCC</dt> 
<dd>Controller Capability Change</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_SHIFT</dt> 
<dd>20 bit shift</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_MASK</dt> 
<dd>12 bit mask - 0xfff</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_NS</dt> 
<dd>Namespace Scope</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_CTRL</dt> 
<dd>Controller Scope</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_NVM_SET</dt> 
<dd>NVM Set Scope</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_ENDGRP</dt> 
<dd>Endurance Group Scope</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_DOMAIN</dt> 
<dd>Domain Scope</dd> 
<dt>NVME_MI_CMD_SUPPORTED_EFFECTS_SCOPE_NSS</dt> 
<dd>NVM Subsystem Scope</dd>
</dl>
