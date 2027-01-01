---
title: "nvme_mi_admin_get_log_predictable_lat_nvmset(2)"
name: "nvme_mi_admin_get_log_predictable_lat_nvmset"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_predictable_lat_nvmset/"
description: "nvme_mi_admin_get_log_predictable_lat_nvmset – Predictable Latency Per NVM Set"
---

<p>nvme_mi_admin_get_log_predictable_lat_nvmset – Predictable Latency Per NVM Set</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_predictable_lat_nvmset (nvme_mi_ctrl_t ctrl , __u16 nvmsetid , struct nvme_nvmset_predictable_lat_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>nvmsetid</dt> 
<dd>NVM set id</dd> 
<dt>log</dt> 
<dd>User address to store the predictable latency log</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
