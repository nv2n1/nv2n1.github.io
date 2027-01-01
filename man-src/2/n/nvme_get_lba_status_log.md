---
title: "nvme_get_lba_status_log(2)"
name: "nvme_get_lba_status_log"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_get_lba_status_log/"
description: "nvme_get_lba_status_log – Retrieve the LBA Status log page"
---

<p>nvme_get_lba_status_log – Retrieve the LBA Status log page</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_get_lba_status_log (int fd , bool rae , struct nvme_lba_status_log **log );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of the nvme device</dd> 
<dt>rae</dt> 
<dd>Retain asynchronous events</dd> 
<dt>log</dt> 
<dd>On success, set to the value of the allocated and retrieved log.</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
