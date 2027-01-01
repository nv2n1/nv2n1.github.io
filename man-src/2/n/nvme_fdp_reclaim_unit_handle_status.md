---
title: "nvme_fdp_reclaim_unit_handle_status(2)"
name: "nvme_fdp_reclaim_unit_handle_status"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_fdp_reclaim_unit_handle_status/"
description: "nvme_fdp_reclaim_unit_handle_status – Get reclaim unit handle status"
---

<p>nvme_fdp_reclaim_unit_handle_status – Get reclaim unit handle status</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_fdp_reclaim_unit_handle_status (int fd , __u32 nsid , __u32 data_len , void *data );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>nsid</dt> 
<dd>Namespace identifier</dd> 
<dt>data_len</dt> 
<dd>Length of response buffer</dd> 
<dt>data</dt> 
<dd>Response buffer</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
