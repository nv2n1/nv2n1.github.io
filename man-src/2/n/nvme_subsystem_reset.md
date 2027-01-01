---
title: "nvme_subsystem_reset(2)"
name: "nvme_subsystem_reset"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_reset/"
description: "nvme_subsystem_reset – Initiate a subsystem reset"
---

<p>nvme_subsystem_reset – Initiate a subsystem reset</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_subsystem_reset (int fd );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fd</dt> 
<dd>File descriptor of nvme device</dd>
</dl> <h2>DESCRIPTION</h2>
<p>This should only be sent to controller handles, not to namespaces.</p> <h2>RETURN</h2>
<p>Zero if a subsystem reset was initiated or -1 with errno set otherwise.</p>
