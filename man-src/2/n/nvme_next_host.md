---
title: "nvme_next_host(2)"
name: "nvme_next_host"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_next_host/"
description: "nvme_next_host – Next host iterator"
---

<p>nvme_next_host – Next host iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_host_t nvme_next_host (nvme_root_t r , nvme_host_t h );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd><i>nvme_root_t</i> object</dd> 
<dt>h</dt> 
<dd>Previous <i>nvme_host_t</i> iterator</dd>
</dl> <h2>RETURN</h2>
<p>Next <i>nvme_host_t</i> object in an iterator</p>
