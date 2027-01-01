---
title: "nvme_get_log_reachability_associations(2)"
name: "nvme_get_log_reachability_associations"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_reachability_associations/"
description: "nvme_get_log_reachability_associations – Retrieve Reachability Associations Log"
---

<p>nvme_get_log_reachability_associations – Retrieve Reachability Associations Log</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_reachability_associations (int fd , bool rao , bool rae , __u32 len , struct nvme_reachability_associations_log *log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>rao</dt> 
<dd>Return associations only</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>len</dt> 
<dd>The allocated length of the log page</dd> 
<dt>log</dt> 
<dd>User address to store the log page</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise</p>
