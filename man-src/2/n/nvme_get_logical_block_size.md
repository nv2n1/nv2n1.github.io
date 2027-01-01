---
title: "nvme_get_logical_block_size(2)"
name: "nvme_get_logical_block_size"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_logical_block_size/"
description: "nvme_get_logical_block_size – Retrieve block size"
---

<p>nvme_get_logical_block_size – Retrieve block size</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_logical_block_size (int fd , __u32 nsid , int *blksize );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace id</dd> 
<dt>blksize</dt> 
<dd>Pointer to where the block size will be set on success</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
