---
title: "nvme_resv_release(2)"
name: "nvme_resv_release"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_resv_release/"
description: "nvme_resv_release – Send an nvme reservation release"
---

<p>nvme_resv_release – Send an nvme reservation release</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_resv_release (struct nvme_resv_release_args *args );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>args</dt> 
<dd><i>struct nvme_resv_release_args</i> argument structure</dd>
</dl> <h2>RETURN</h2>
<p>The nvme command status if a response was received (see <i>enum nvme_status_field</i>) or -1 with errno set otherwise.</p>
