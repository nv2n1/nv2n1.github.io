---
title: "nvme_ctrl_first_path(2)"
name: "nvme_ctrl_first_path"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_first_path/"
description: "nvme_ctrl_first_path – Start path iterator"
---

<p>nvme_ctrl_first_path – Start path iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_path_t nvme_ctrl_first_path (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>RETURN</h2>
<p>First <i>nvme_path_t</i> object of an <i>c</i> iterator</p>
