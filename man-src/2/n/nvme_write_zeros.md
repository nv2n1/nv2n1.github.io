---
title: "nvme_write_zeros(2)"
name: "nvme_write_zeros"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_write_zeros/"
description: "nvme_write_zeros – Submit an nvme write zeroes command"
---

<p>nvme_write_zeros – Submit an nvme write zeroes command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_write_zeros (struct nvme_io_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_io_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Write Zeroes command sets a range of logical blocks to zero. After successful completion of this command, the value returned by subsequent reads of logical blocks in this range shall be all bytes cleared to 0h until a write occurs to this LBA range.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
