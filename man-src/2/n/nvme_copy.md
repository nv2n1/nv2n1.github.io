---
title: "nvme_copy(2)"
name: "nvme_copy"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_copy/"
description: "nvme_copy – Copy command"
---

<p>nvme_copy – Copy command</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_copy (struct nvme_copy_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_copy_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
