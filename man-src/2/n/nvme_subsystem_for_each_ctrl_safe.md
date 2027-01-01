---
title: "nvme_subsystem_for_each_ctrl_safe(2)"
name: "nvme_subsystem_for_each_ctrl_safe"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_for_each_ctrl_safe/"
description: "nvme_subsystem_for_each_ctrl_safe – Traverse controllers"
---

<p>nvme_subsystem_for_each_ctrl_safe – Traverse controllers</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_subsystem_for_each_ctrl_safe (s , c , _c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd><i>nvme_subsystem_t</i> object</dd> 
<dt>c</dt> 
<dd>Controller instance</dd> 
<dt>_c</dt> 
<dd>A <i>nvme_ctrl_t_node</i> to use as temporary storage</dd>
</dl>
