---
title: "nvme_cmd_effects(2)"
name: "nvme_cmd_effects"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_cmd_effects/"
description: "enum nvme_cmd_effects – Commands Supported and Effects"
---

<p>enum nvme_cmd_effects – Commands Supported and Effects</p> <h2>SYNOPSIS</h2>
<p>enum nvme_cmd_effects { NVME_CMD_EFFECTS_CSUPP , NVME_CMD_EFFECTS_LBCC , NVME_CMD_EFFECTS_NCC , NVME_CMD_EFFECTS_NIC , NVME_CMD_EFFECTS_CCC , NVME_CMD_EFFECTS_CSER_MASK , NVME_CMD_EFFECTS_CSE_MASK , NVME_CMD_EFFECTS_UUID_SEL</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>NVME_CMD_EFFECTS_CSUPP</dt> 
<dd>Command Supported</dd> 
<dt>NVME_CMD_EFFECTS_LBCC</dt> 
<dd>Logical Block Content Change</dd> 
<dt>NVME_CMD_EFFECTS_NCC</dt> 
<dd>Namespace Capability Change</dd> 
<dt>NVME_CMD_EFFECTS_NIC</dt> 
<dd>Namespace Inventory Change</dd> 
<dt>NVME_CMD_EFFECTS_CCC</dt> 
<dd>Controller Capability Change</dd> 
<dt>NVME_CMD_EFFECTS_CSER_MASK</dt> 
<dd>Command Submission and Execution Relaxations</dd> 
<dt>NVME_CMD_EFFECTS_CSE_MASK</dt> 
<dd>Command Submission and Execution</dd> 
<dt>NVME_CMD_EFFECTS_UUID_SEL</dt> 
<dd>UUID Selection Supported</dd>
</dl>
