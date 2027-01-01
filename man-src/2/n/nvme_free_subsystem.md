---
title: "nvme_free_subsystem(2)"
name: "nvme_free_subsystem"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_free_subsystem/"
description: "nvme_free_subsystem – Free a subsystem"
---

<p>nvme_free_subsystem – Free a subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_free_subsystem (struct nvme_subsystem *s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>subsystem</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Frees <i>s</i> and all related objects.</p>
