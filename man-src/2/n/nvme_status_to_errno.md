---
title: "nvme_status_to_errno(2)"
name: "nvme_status_to_errno"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_to_errno/"
description: "nvme_status_to_errno – Converts nvme return status to errno"
---

<p>nvme_status_to_errno – Converts nvme return status to errno</p> <h2>SYNOPSIS</h2>
<pre><code>__u8 nvme_status_to_errno (int status , bool fabrics );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>status</dt> 
<dd>Return status from an nvme passthrough command</dd> 
<dt>fabrics</dt> 
<dd>Set to true if <i>status</i> is to a fabrics target.</dd>
</dl> <h2>RETURN</h2>
<p>An errno representing the nvme status if it is an nvme status field, or unchanged status is &lt; 0 since errno is already set.</p>
