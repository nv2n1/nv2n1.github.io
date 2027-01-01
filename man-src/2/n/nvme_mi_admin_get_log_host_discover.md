---
title: "nvme_mi_admin_get_log_host_discover(2)"
name: "nvme_mi_admin_get_log_host_discover"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_host_discover/"
description: "nvme_mi_admin_get_log_host_discover – Retrieve Host Discovery Log"
---

<p>nvme_mi_admin_get_log_host_discover – Retrieve Host Discovery Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_host_discover (nvme_mi_ctrl_t ctrl , bool allhoste , bool rae , __u32 len , struct nvme_host_discover_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
<dt>allhoste</dt> 
<dd>All host entries</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>
