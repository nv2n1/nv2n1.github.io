---
title: "nvmf_register_ctrl(2)"
name: "nvmf_register_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvmf_register_ctrl/"
description: "nvmf_register_ctrl – Perform registration task with a DC"
---

<p>nvmf_register_ctrl – Perform registration task with a DC</p> <h2>SYNOPSIS</h2>
<pre><code>int nvmf_register_ctrl (nvme_ctrl_t c , enum nvmf_dim_tas tas , __u32 *result );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>tas</dt> 
<dd>Task field of the Command Dword 10 (cdw10). Indicates whether to perform a Registration, Deregistration, or Registration-update.</dd> 
<dt>result</dt> 
<dd>The command-specific result returned by the DC upon command completion.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Perform registration task with a Discovery Controller (DC). Three tasks are supported: register, deregister, and registration update.</p> <h2>RETURN</h2>
<p>0 on success; on failure -1 is returned and errno is set</p>
