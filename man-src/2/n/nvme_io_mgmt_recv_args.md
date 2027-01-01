---
title: "nvme_io_mgmt_recv_args(2)"
name: "nvme_io_mgmt_recv_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_io_mgmt_recv_args/"
description: "struct nvme_io_mgmt_recv_args – Arguments for the NVMe I/O Management Receive command"
---

<p>struct nvme_io_mgmt_recv_args – Arguments for the NVMe I/O Management Receive command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_io_mgmt_recv_args {
void *data;
int args_size;
int fd;
__u32 nsid;
__u32 data_len;
__u32 timeout;
__u16 mos;
__u8 mo;
};</code></pre><h2>Members</h2>
<dl> 
<dt>data</dt> 
<dd>Userspace address of the data</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_io_mgmt_recv_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>data_len</dt> 
<dd>Length of <i>data</i></dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>mos</dt> 
<dd>Management Operation Specific</dd> 
<dt>mo</dt> 
<dd>Management Operation</dd>
</dl>
