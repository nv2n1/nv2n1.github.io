---
title: "nvme_directive_recv(2)"
name: "nvme_directive_recv"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_directive_recv/"
description: "nvme_directive_recv – Receive directive specific data"
---

<p>nvme_directive_recv – Receive directive specific data</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_directive_recv (struct nvme_directive_recv_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_directive_recv_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
