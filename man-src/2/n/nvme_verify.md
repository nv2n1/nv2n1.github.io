---
title: "nvme_verify(2)"
name: "nvme_verify"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_verify/"
description: "nvme_verify – Send an nvme verify command"
---

<p>nvme_verify – Send an nvme verify command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_verify (struct nvme_io_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_io_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Verify command verifies integrity of stored information by reading data and metadata, if applicable, for the LBAs indicated without transferring any data or metadata to the host.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
