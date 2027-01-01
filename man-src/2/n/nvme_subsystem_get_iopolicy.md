---
title: "nvme_subsystem_get_iopolicy(2)"
name: "nvme_subsystem_get_iopolicy"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_get_iopolicy/"
description: "nvme_subsystem_get_iopolicy – Return the IO policy of subsytem"
---

<p>nvme_subsystem_get_iopolicy – Return the IO policy of subsytem</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_subsystem_get_iopolicy (nvme_subsystem_t s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>nvme_subsystem_t object</dd>
</dl> <h2>RETURN</h2>
<p>IO policy used by current subsystem</p>
