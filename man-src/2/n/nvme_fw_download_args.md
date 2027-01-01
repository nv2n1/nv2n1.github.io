---
title: "nvme_fw_download_args(2)"
name: "nvme_fw_download_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_download_args/"
description: "struct nvme_fw_download_args – Arguments for the NVMe Firmware Download command"
---

<p>struct nvme_fw_download_args – Arguments for the NVMe Firmware Download command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fw_download_args {
__u32 *result;
void *data;
int args_size;
int fd;
__u32 timeout;
__u32 offset;
__u32 data_len;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>data</dt> 
<dd>Userspace address of the firmware data</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_fw_download_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>offset</dt> 
<dd>Offset in the firmware data</dd> 
<dt>data_len</dt> 
<dd>Length of data in this command in bytes</dd>
</dl>
