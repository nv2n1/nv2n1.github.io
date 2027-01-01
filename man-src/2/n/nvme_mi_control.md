---
title: "nvme_mi_control(2)"
name: "nvme_mi_control"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_control/"
description: "nvme_mi_control – Perform a Control Primitive command"
---

<p>nvme_mi_control – Perform a Control Primitive command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_control (nvme_mi_ep_t ep , __u8 opcode , __u16 cpsp , __u16 *result_cpsr );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ep</dt> 
<dd>endpoint for MI communication</dd> 
<dt>opcode</dt> 
<dd>Control Primitive opcode (using <i>enum nvme_mi_control_opcode</i>)</dd> 
<dt>cpsp</dt> 
<dd>Control Primitive Specific Parameter</dd> 
<dt>result_cpsr</dt> 
<dd>Optional field to return the result from the CPSR field</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform a Control Primitive command, using the opcode specified in <i>opcode</i> Stores the result from the CPSR field in <i>result_cpsr</i> if set.</p>
<p>See: <i>enum nvme_mi_control_opcode</i></p> <h2>RETURN</h2>
<p>0 on success, non-zero on failure</p>
