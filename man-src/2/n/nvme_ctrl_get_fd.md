---
title: "nvme_ctrl_get_fd(2)"
name: "nvme_ctrl_get_fd"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_get_fd/"
description: "nvme_ctrl_get_fd – Get associated file descriptor"
---

<p>nvme_ctrl_get_fd – Get associated file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ctrl_get_fd (nvme_ctrl_t c );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>c</dt> 
<dd>Controller instance</dd>
</dl> <h2>DESCRIPTION</h2>
<p>libnvme will <b>open</b> the file (if not already opened) and keep an internal copy of the file descriptor. Following calls to this API retrieve the internal cached copy of the file descriptor. The file will remain opened and the fd will remain cached until the controller object is deleted or <b>nvme_ctrl_release_fd</b> is called.</p> <h2>RETURN</h2>
<p>File descriptor associated with <i>c</i> or -1</p>
