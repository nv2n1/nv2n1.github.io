---
title: "nvme_write(2)"
name: "nvme_write"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_write/"
description: "nvme_write – Submit an nvme user write command"
---

<p>nvme_write – Submit an nvme user write command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_write (struct nvme_io_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_io_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
