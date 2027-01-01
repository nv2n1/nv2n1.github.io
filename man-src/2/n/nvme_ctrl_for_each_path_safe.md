---
title: "nvme_ctrl_for_each_path_safe(2)"
name: "nvme_ctrl_for_each_path_safe"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_for_each_path_safe/"
description: "nvme_ctrl_for_each_path_safe – Traverse paths"
---

<p>nvme_ctrl_for_each_path_safe – Traverse paths</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_for_each_path_safe (c , p , _p );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>p</dt> 
<dd><i>nvme_path_t</i> object</dd> 
<dt>_p</dt> 
<dd>A <i>nvme_path_t_node</i> to use as temporary storage</dd>
</dl>
