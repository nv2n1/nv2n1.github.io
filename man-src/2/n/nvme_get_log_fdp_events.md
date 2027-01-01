---
title: "nvme_get_log_fdp_events(2)"
name: "nvme_get_log_fdp_events"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_fdp_events/"
description: "nvme_get_log_fdp_events – Get Flexible Data Placement events"
---

<p>nvme_get_log_fdp_events – Get Flexible Data Placement events</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_fdp_events (int fd , __u16 egid , bool host_events , __u32 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>egid</dt> 
<dd>Endurance group identifier</dd> 
<dt>host_events</dt> 
<dd>Whether to report host or controller events</dd> 
<dt>offset</dt> 
<dd>Offset into log page</dd> 
<dt>len</dt> 
<dd>Length (in bytes) of provided user buffer to hold the log data</dd> 
<dt>log</dt> 
<dd>Log page data buffer</dd>
</dl>
