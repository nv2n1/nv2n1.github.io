---
title: "nvme_get_property_args(2)"
name: "nvme_get_property_args"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_property_args/"
description: "struct nvme_get_property_args – Arguments for NVMe Get Property command"
---

<p>struct nvme_get_property_args – Arguments for NVMe Get Property command</p> <h2>SYNOPSIS</h2>
<pre><code>struct nvme_get_property_args {
__u64 *value;
int args_size;
int fd;
__u32 timeout;
int offset;
};</code></pre><h2>Members</h2>
<dl> 
<dt>value</dt> 
<dd>Where the property's value will be stored on success</dd> 
<dt>args_size</dt> 
<dd>Size of <i>struct nvme_get_property_args</i></dd> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>timeout</dt> 
<dd>Timeout in ms</dd> 
<dt>offset</dt> 
<dd>Property offset from the base to retrieve</dd>
</dl>
