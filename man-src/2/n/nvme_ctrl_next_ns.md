---
title: "nvme_ctrl_next_ns(2)"
name: "nvme_ctrl_next_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_next_ns/"
description: "nvme_ctrl_next_ns – Next namespace iterator"
---

<p>nvme_ctrl_next_ns – Next namespace iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ns_t nvme_ctrl_next_ns (nvme_ctrl_t c , nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>n</dt> 
<dd>Previous nvme_ns_t iterator</dd>
</dl> <h2>RETURN</h2>
<p>Next nvme_ns_t object of an <i>c</i> iterator</p>
