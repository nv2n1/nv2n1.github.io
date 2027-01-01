---
title: "nvme_subsystem_set_application(2)"
name: "nvme_subsystem_set_application"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_set_application/"
description: "nvme_subsystem_set_application – Set the application string"
---

<p>nvme_subsystem_set_application – Set the application string</p> <h2>SYNOPSIS</h2>
<pre><code>void nvme_subsystem_set_application (nvme_subsystem_t s , const char *a );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd>nvme_subsystem_t object</dd> 
<dt>a</dt> 
<dd>application string</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Sets the managing application string for <i>s</i>.</p>
