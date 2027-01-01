---
title: "nvme_get_log_fdp_configurations(2)"
name: "nvme_get_log_fdp_configurations"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_fdp_configurations/"
description: "nvme_get_log_fdp_configurations – Get list of Flexible Data Placement configurations"
---

<p>nvme_get_log_fdp_configurations – Get list of Flexible Data Placement configurations</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_fdp_configurations (int fd , __u16 egid , __u32 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>egid</dt> 
<dd>Endurance group identifier</dd> 
<dt>offset</dt> 
<dd>Offset into log page</dd> 
<dt>len</dt> 
<dd>Length (in bytes) of provided user buffer to hold the log data</dd> 
<dt>log</dt> 
<dd>Log page data buffer</dd>
</dl>
