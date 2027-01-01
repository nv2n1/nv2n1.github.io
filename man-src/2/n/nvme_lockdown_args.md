---
title: "nvme_lockdown_args(2)"
name: "nvme_lockdown_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_lockdown_args/"
description: "struct nvme_lockdown_args – Arguments for the NVME Lockdown command"
---

<p>struct nvme_lockdown_args – Arguments for the NVME Lockdown command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_lockdown_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u8 scp;
__u8 prhbt;
__u8 ifc;
__u8 ofi;
__u8 uuidx;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_lockdown_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms (0 for default timeout)</dd> 
<dt>scp</dt> 
<dd>Scope of the command</dd> 
<dt>prhbt</dt> 
<dd>Prohibit or allow the command opcode or Set Features command</dd> 
<dt>ifc</dt> 
<dd>Affected interface</dd> 
<dt>ofi</dt> 
<dd>Opcode or Feature Identifier</dd> 
<dt>uuidx</dt> 
<dd>UUID Index if controller supports this id selection method</dd>
</dl>
