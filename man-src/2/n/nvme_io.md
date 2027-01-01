---
title: "nvme_io(2)"
name: "nvme_io"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_io/"
description: "nvme_io – Submit an nvme user I/O command"
---

<p>nvme_io – Submit an nvme user I/O command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_io (struct nvme_io_args *args , __u8 opcode );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_io_args</i> argument structure</dd> 
<dt>opcode</dt> 
<dd>Opcode to execute</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
