---
title: "nvme_ns_attach(2)"
name: "nvme_ns_attach"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_attach/"
description: "nvme_ns_attach – Attach or detach namespace to controller(s)"
---

<p>nvme_ns_attach – Attach or detach namespace to controller(s)</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ns_attach (struct nvme_ns_attach_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_ns_attach_args</i> Argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
