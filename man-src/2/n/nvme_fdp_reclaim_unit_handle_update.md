---
title: "nvme_fdp_reclaim_unit_handle_update(2)"
name: "nvme_fdp_reclaim_unit_handle_update"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_reclaim_unit_handle_update/"
description: "nvme_fdp_reclaim_unit_handle_update – Update a list of reclaim unit handles"
---

<p>nvme_fdp_reclaim_unit_handle_update – Update a list of reclaim unit handles</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_fdp_reclaim_unit_handle_update (int fd , __u32 nsid , unsigned int npids , __u16 *pids );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>npids</dt> 
<dd>Number of placement identifiers</dd> 
<dt>pids</dt> 
<dd>List of placement identifiers</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
