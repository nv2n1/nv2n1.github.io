---
title: "nvme_get_log_discovery(2)"
name: "nvme_get_log_discovery"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_discovery/"
description: "nvme_get_log_discovery – Retrieve Discovery log page"
---

<p>nvme_get_log_discovery – Retrieve Discovery log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_discovery (int fd , bool rae , __u32 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>offset</dt> 
<dd>Offset of this log to retrieve</dd> 
<dt>len</dt> 
<dd>The allocated size for this portion of the log</dd> 
<dt>log</dt> 
<dd>User address to store the discovery log</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Supported only by fabrics discovery controllers, returning discovery records.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
