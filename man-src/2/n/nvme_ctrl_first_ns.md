---
title: "nvme_ctrl_first_ns(2)"
name: "nvme_ctrl_first_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_first_ns/"
description: "nvme_ctrl_first_ns – Start namespace iterator"
---

<p>nvme_ctrl_first_ns – Start namespace iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ns_t nvme_ctrl_first_ns (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>First <i>nvme_ns_t</i> object of an <i>c</i> iterator</p>
