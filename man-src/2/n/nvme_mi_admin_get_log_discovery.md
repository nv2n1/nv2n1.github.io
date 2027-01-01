---
title: "nvme_mi_admin_get_log_discovery(2)"
name: "nvme_mi_admin_get_log_discovery"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_admin_get_log_discovery/"
description: "nvme_mi_admin_get_log_discovery – Retrieve Discovery log page"
---

<p>nvme_mi_admin_get_log_discovery – Retrieve Discovery log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_mi_admin_get_log_discovery (nvme_mi_ctrl_t ctrl , bool rae , __u32 offset , __u32 len , void *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>ctrl</dt> 
<dd>Controller to query</dd> 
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
