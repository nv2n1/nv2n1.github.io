---
title: "nvme_set_property_args(2)"
name: "nvme_set_property_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_set_property_args/"
description: "struct nvme_set_property_args – Arguments for NVMe Set Property command"
---

<p>struct nvme_set_property_args – Arguments for NVMe Set Property command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_set_property_args {
__u64 value;
__u32 *result;
int args_size;
int fd;
__u32 timeout;
int offset;
};</code></pre><h2>Members</h2>
<dl> 
<dt>value</dt> 
<dd>The value to set the property</dd> 
<dt>result</dt> 
<dd>The command completion result from CQE dword0</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_set_property_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>offset</dt> 
<dd>Property offset from the base to set</dd>
</dl>
