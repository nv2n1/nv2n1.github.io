---
title: "nvme_ctrl_set_discovered(2)"
name: "nvme_ctrl_set_discovered"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_discovered/"
description: "nvme_ctrl_set_discovered – Set the 'discovered' flag"
---

<p>nvme_ctrl_set_discovered – Set the 'discovered' flag</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_discovered (nvme_ctrl_t c , bool discovered );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>nvme_ctrl_t object</dd> 
<dt>discovered</dt> 
<dd>Value of the 'discovered' flag</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the 'discovered' flag of <i>c</i> to <i>discovered</i></p>
