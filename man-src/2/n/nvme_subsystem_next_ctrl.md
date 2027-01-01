---
title: "nvme_subsystem_next_ctrl(2)"
name: "nvme_subsystem_next_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_next_ctrl/"
description: "nvme_subsystem_next_ctrl – Next ctrl iterator"
---

<p>nvme_subsystem_next_ctrl – Next ctrl iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ctrl_t nvme_subsystem_next_ctrl (nvme_subsystem_t s , nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd><i>nvme_subsystem_t</i> object</dd> 
<dt>c</dt> 
<dd>Previous controller instance of an <i>s</i> iterator</dd>
</dl> <h2>RETURN</h2>
<p>Next controller of an <i>s</i> iterator</p>
