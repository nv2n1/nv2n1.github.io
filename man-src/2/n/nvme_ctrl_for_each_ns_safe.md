---
title: "nvme_ctrl_for_each_ns_safe(2)"
name: "nvme_ctrl_for_each_ns_safe"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_for_each_ns_safe/"
description: "nvme_ctrl_for_each_ns_safe – Traverse namespaces"
---

<p>nvme_ctrl_for_each_ns_safe – Traverse namespaces</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_for_each_ns_safe (c , n , _n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>n</dt> 
<dd><i>nvme_ns_t</i> object</dd> 
<dt>_n</dt> 
<dd>A <i>nvme_ns_t_node</i> to use as temporary storage</dd>
</dl>
