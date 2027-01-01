---
title: "nvme_compare(2)"
name: "nvme_compare"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_compare/"
description: "nvme_compare – Submit an nvme user compare command"
---

<p>nvme_compare – Submit an nvme user compare command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_compare (struct nvme_io_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_io_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
