---
title: "nvme_next_subsystem(2)"
name: "nvme_next_subsystem"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_next_subsystem/"
description: "nvme_next_subsystem – Next subsystem iterator"
---

<p>nvme_next_subsystem – Next subsystem iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_subsystem_t nvme_next_subsystem (nvme_host_t h , nvme_subsystem_t s );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd><i>nvme_host_t</i> object</dd> 
<dt>s</dt> 
<dd>Previous <i>nvme_subsystem_t</i> iterator</dd>
</dl> <h2>RETURN</h2>
<p>next <i>nvme_subsystem_t</i> object in an iterator</p>
