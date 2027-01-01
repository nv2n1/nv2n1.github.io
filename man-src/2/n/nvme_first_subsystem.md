---
title: "nvme_first_subsystem(2)"
name: "nvme_first_subsystem"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_first_subsystem/"
description: "nvme_first_subsystem – Start subsystem iterator"
---

<p>nvme_first_subsystem – Start subsystem iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_subsystem_t nvme_first_subsystem (nvme_host_t h );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd><i>nvme_host_t</i> object</dd>
</dl> <h2>RETURN</h2>
<p>first <i>nvme_subsystem_t</i> object in an iterator</p>
