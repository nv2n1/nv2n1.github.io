---
title: "nvme_dim_args(2)"
name: "nvme_dim_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dim_args/"
description: "struct nvme_dim_args – Arguments for the Discovery Information Management (DIM) command"
---

<p>struct nvme_dim_args – Arguments for the Discovery Information Management (DIM) command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_dim_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 data_len;
__u8 tas;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>Set on completion to the command's CQE DWORD 0 controller response.</dd> 
<dt>data</dt> 
<dd>Pointer to the DIM data</dd> 
<dt>args_size</dt> 
<dd>Length of the structure</dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>data_len</dt> 
<dd>Length of <i>data</i></dd> 
<dt>tas</dt> 
<dd>Task field of the Command Dword 10 (cdw10)</dd>
</dl>
