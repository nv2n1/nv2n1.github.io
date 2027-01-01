---
title: "nvme_status_code_type(2)"
name: "nvme_status_code_type"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_status_code_type/"
description: "nvme_status_code_type – Returns the NVMe Status Code Type"
---

<p>nvme_status_code_type – Returns the NVMe Status Code Type</p> <h2>SYNOPSIS</h2>
<pre><code>__u16 nvme_status_code_type (__u16 status_field );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>status_field</dt> 
<dd>The NVMe Completion Queue Entry's Status Field See <i>enum nvme_status_field</i></dd>
</dl> <h2>RETURN</h2>
<p>status code type</p>
