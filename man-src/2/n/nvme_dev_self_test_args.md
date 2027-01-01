---
title: "nvme_dev_self_test_args(2)"
name: "nvme_dev_self_test_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dev_self_test_args/"
description: "struct nvme_dev_self_test_args – Arguments for the NVMe Device Self Test command"
---

<p>struct nvme_dev_self_test_args – Arguments for the NVMe Device Self Test command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_dev_self_test_args {
__u32 *result;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_dst_stc stc;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_dev_self_test_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to test</dd> 
<dt>stc</dt> 
<dd>Self test code, see <i>enum nvme_dst_stc</i></dd>
</dl>
