---
title: "nvme_ctrl_set_persistent(2)"
name: "nvme_ctrl_set_persistent"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_set_persistent/"
description: "nvme_ctrl_set_persistent – Set the 'persistent' flag"
---

<p>nvme_ctrl_set_persistent – Set the 'persistent' flag</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_ctrl_set_persistent (nvme_ctrl_t c , bool persistent );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>persistent</dt> 
<dd>value of the 'persistent' flag</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Set the 'persistent' flag of <i>c</i> to <i>persistent</i></p>
