---
title: "nvme_get_log_page(2)"
name: "nvme_get_log_page"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_log_page/"
description: "nvme_get_log_page – Get log page data"
---

<p>nvme_get_log_page – Get log page data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_log_page (int fd , __u32 xfer_len , struct nvme_get_log_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd> 
<dt>xfer_len</dt> 
<dd>Max log transfer size per request to split the total.</dd> 
<dt>args</dt> 
<dd><i>struct nvme_get_log_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
