---
title: "nvme_fw_commit_args(2)"
name: "nvme_fw_commit_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fw_commit_args/"
description: "struct nvme_fw_commit_args – Arguments for the NVMe Firmware Commit command"
---

<p>struct nvme_fw_commit_args – Arguments for the NVMe Firmware Commit command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_fw_commit_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
enum nvme_fw_commit_ca action;
__u8 slot;
bool bpid;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_fw_commit_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>action</dt> 
<dd>Action to use for the firmware image, see <i>enum nvme_fw_commit_ca</i></dd> 
<dt>slot</dt> 
<dd>Firmware slot to commit the downloaded image</dd> 
<dt>bpid</dt> 
<dd>Set to true to select the boot partition id</dd>
</dl>
