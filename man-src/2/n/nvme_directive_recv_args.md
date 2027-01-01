---
title: "nvme_directive_recv_args(2)"
name: "nvme_directive_recv_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_recv_args/"
description: "struct nvme_directive_recv_args – Arguments for the NVMe Directive Receive command"
---

<p>struct nvme_directive_recv_args – Arguments for the NVMe Directive Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_directive_recv_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_directive_receive_doper doper;
enum nvme_directive_dtype dtype;
__u32 cdw12;
__u32 data_len;
__u16 dspec;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>If successful, the CQE dword0 value</dd> 
<dt>data</dt> 
<dd>Userspace address of data payload</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_directive_recv_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID, if applicable</dd> 
<dt>doper</dt> 
<dd>Directive send operation, see <i>enum nvme_directive_send_doper</i></dd> 
<dt>dtype</dt> 
<dd>Directive type, see <i>enum nvme_directive_dtype</i></dd> 
<dt>cdw12</dt> 
<dd>Directive specific command dword12</dd> 
<dt>data_len</dt> 
<dd>Length of data payload in bytes</dd> 
<dt>dspec</dt> 
<dd>Directive specific field</dd>
</dl>
