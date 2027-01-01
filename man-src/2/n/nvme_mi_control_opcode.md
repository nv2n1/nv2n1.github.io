---
title: "nvme_mi_control_opcode(2)"
name: "nvme_mi_control_opcode"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_control_opcode/"
description: "enum nvme_mi_control_opcode – Operation code for Control Primitives."
---

<p>enum nvme_mi_control_opcode – Operation code for Control Primitives.</p> <h2>SYNOPSIS</h2>
<p>enum nvme_mi_control_opcode { nvme_mi_control_opcode_pause , nvme_mi_control_opcode_resume , nvme_mi_control_opcode_abort , nvme_mi_control_opcode_get_state , nvme_mi_control_opcode_replay</p><pre><code>};</code></pre><h2>Constants</h2>
<dl> 
<dt>nvme_mi_control_opcode_pause</dt> 
<dd>Suspend response transmission/timeout</dd> 
<dt>nvme_mi_control_opcode_resume</dt> 
<dd>Resume from a paused condition</dd> 
<dt>nvme_mi_control_opcode_abort</dt> 
<dd>Re-initialize a Command Slot to the Idle state</dd> 
<dt>nvme_mi_control_opcode_get_state</dt> 
<dd>Get the state of a Command Slot</dd> 
<dt>nvme_mi_control_opcode_replay</dt> 
<dd>Retransmit the Response Message</dd>
</dl>
