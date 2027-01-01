---
title: "nvme_ns_attach_args(2)"
name: "nvme_ns_attach_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_attach_args/"
description: "struct nvme_ns_attach_args – Arguments for Nvme Namespace Management command"
---

<p>struct nvme_ns_attach_args – Arguments for Nvme Namespace Management command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_ns_attach_args {
__u32 *result;
struct nvme_ctrl_list *ctrlist;
int args_size;
int fd;
__u32 timeout;
__u32 nsid;
enum nvme_ns_attach_sel sel;
};</code></pre><h2>Members</h2>
<dl> 
<dt>result</dt> 
<dd>NVMe command result</dd> 
<dt>ctrlist</dt> 
<dd>Controller list to modify attachment state of nsid</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_ns_attach_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>nsid</dt> 
<dd>Namespace ID to execute attach selection</dd> 
<dt>sel</dt> 
<dd>Attachment selection, see <i>enum nvme_ns_attach_sel</i></dd>
</dl>
