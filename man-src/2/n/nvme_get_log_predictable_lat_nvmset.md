---
title: "nvme_get_log_predictable_lat_nvmset(2)"
name: "nvme_get_log_predictable_lat_nvmset"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_predictable_lat_nvmset/"
description: "nvme_get_log_predictable_lat_nvmset – Predictable Latency Per NVM Set"
---

<p>nvme_get_log_predictable_lat_nvmset – Predictable Latency Per NVM Set</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_predictable_lat_nvmset (int fd , __u16 nvmsetid , struct nvme_nvmset_predictable_lat_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nvmsetid</dt> 
<dd>NVM set id</dd> 
<dt>log</dt> 
<dd>User address to store the predictable latency log</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
