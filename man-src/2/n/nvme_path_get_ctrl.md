---
title: "nvme_path_get_ctrl(2)"
name: "nvme_path_get_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_path_get_ctrl/"
description: "nvme_path_get_ctrl – Parent controller of an nvme_path_t object"
---

<p>nvme_path_get_ctrl – Parent controller of an nvme_path_t object</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_path_get_ctrl (nvme_path_t p );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>p</dt> 
<dd><i>nvme_path_t</i> object</dd>
</dl> <h2>RETURN</h2>
<p>Parent controller if present</p>
