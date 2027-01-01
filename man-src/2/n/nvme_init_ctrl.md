---
title: "nvme_init_ctrl(2)"
name: "nvme_init_ctrl"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_init_ctrl/"
description: "nvme_init_ctrl – Initialize nvme_ctrl_t object for an existing controller."
---

<p>nvme_init_ctrl – Initialize nvme_ctrl_t object for an existing controller.</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_init_ctrl (nvme_host_t h , nvme_ctrl_t c , int instance );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>nvme_host_t object</dd> 
<dt>c</dt> 
<dd>nvme_ctrl_t object</dd> 
<dt>instance</dt> 
<dd>Instance number (e.g. 1 for nvme1)</dd>
</dl> <h2>RETURN</h2>
<p>The <b>ioctl</b> return code. Typically 0 on success.</p>
