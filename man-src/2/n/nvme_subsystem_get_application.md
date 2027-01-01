---
title: "nvme_subsystem_get_application(2)"
name: "nvme_subsystem_get_application"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_get_application/"
description: "nvme_subsystem_get_application – Return the application string"
---

<p>nvme_subsystem_get_application – Return the application string</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_subsystem_get_application (nvme_subsystem_t s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>nvme_subsystem_t object</dd>
</dl> <h2>RETURN</h2>
<p>Managing application string or NULL if not set.</p>
