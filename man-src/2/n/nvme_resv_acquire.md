---
title: "nvme_resv_acquire(2)"
name: "nvme_resv_acquire"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_acquire/"
description: "nvme_resv_acquire – Send an nvme reservation acquire"
---

<p>nvme_resv_acquire – Send an nvme reservation acquire</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_resv_acquire (struct nvme_resv_acquire_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_resv_acquire</i> argument structure</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The Reservation Acquire command acquires a reservation on a namespace, preempt a reservation held on a namespace, and abort a reservation held on a namespace.</p> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
