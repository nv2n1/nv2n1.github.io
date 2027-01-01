---
title: "nvme_status_get_type(2)"
name: "nvme_status_get_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_get_type/"
description: "nvme_status_get_type – extract the type from a nvme_* return value"
---

<p>nvme_status_get_type – extract the type from a nvme_* return value</p> <h2>SYNOPSIS</h2>
<pre><code>__u32 nvme_status_get_type (int status );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>status</dt> 
<dd>the (non-negative) return value from the NVMe API</dd>
</dl> <h2>RETURN</h2>
<p>the type component of the status.</p>
