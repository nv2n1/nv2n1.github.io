---
title: "nvme_resv_register(2)"
name: "nvme_resv_register"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_register/"
description: "nvme_resv_register – Send an nvme reservation register"
---

<p>nvme_resv_register – Send an nvme reservation register</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_resv_register (struct nvme_resv_register_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_resv_register_args</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Reservation Register command registers, unregisters, or replaces a reservation key.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
