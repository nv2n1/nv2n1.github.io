---
title: "nvme_get_discovery_args(2)"
name: "nvme_get_discovery_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_discovery_args/"
description: "struct nvme_get_discovery_args – Arguments for nvmf_get_discovery_wargs()"
---

<p>struct nvme_get_discovery_args – Arguments for nvmf_get_discovery_wargs()</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_get_discovery_args {
nvme_ctrl_t c;
int args_size;
int max_retries;
__u32 *result;
__u32 timeout;
__u8 lsp;
};</code></pre><h2>Members</h2>
<dl> 
<dt>c</dt> 
<dd>Discovery controller</dd> 
<dt>args_size</dt> 
<dd>Length of the structure</dd> 
<dt>max_retries</dt> 
<dd>Number of retries in case of failure</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms (default: NVME_DEFAULT_IOCTL_TIMEOUT)</dd> 
<dt>lsp</dt> 
<dd>Log specific field (See enum nvmf_log_discovery_lsp)</dd>
</dl>
