---
title: "nvme_write_uncorrectable(2)"
name: "nvme_write_uncorrectable"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_write_uncorrectable/"
description: "nvme_write_uncorrectable – Submit an nvme write uncorrectable command"
---

<p>nvme_write_uncorrectable – Submit an nvme write uncorrectable command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_write_uncorrectable (struct nvme_io_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_io_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Write Uncorrectable command marks a range of logical blocks as invalid. When the specified logical block(s) are read after this operation, a failure is returned with Unrecovered Read Error status. To clear the invalid logical block status, a write operation on those logical blocks is required.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
