---
title: "nvme_dsm(2)"
name: "nvme_dsm"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dsm/"
description: "nvme_dsm – Send an nvme data set management command"
---

<p>nvme_dsm – Send an nvme data set management command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_dsm (struct nvme_dsm_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_dsm_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Dataset Management command is used by the host to indicate attributes for ranges of logical blocks. This includes attributes like frequency that data is read or written, access size, and other information that may be used to optimize performance and reliability, and may be used to deallocate/unmap/trim those logical blocks.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
