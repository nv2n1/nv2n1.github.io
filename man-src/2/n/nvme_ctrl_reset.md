---
title: "nvme_ctrl_reset(2)"
name: "nvme_ctrl_reset"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ctrl_reset/"
description: "nvme_ctrl_reset – Initiate a controller reset"
---

<p>nvme_ctrl_reset – Initiate a controller reset</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_ctrl_reset (int fd );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This should only be sent to controller handles, not to namespaces.</p> <h2>RETURN</h2>
<p>0 if a reset was initiated or -1 with errno set otherwise.</p>
