---
title: "nvme_subsystem_next_ns(2)"
name: "nvme_subsystem_next_ns"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_subsystem_next_ns/"
description: "nvme_subsystem_next_ns – Next namespace iterator"
---

<p>nvme_subsystem_next_ns – Next namespace iterator</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_ns_t nvme_subsystem_next_ns (nvme_subsystem_t s , nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>s</dt> 
<dd><i>nvme_subsystem_t</i> object</dd> 
<dt>n</dt> 
<dd>Previous <i>nvme_ns_t</i> iterator</dd>
</dl> <h2>RETURN</h2>
<p>Next <i>nvme_ns_t</i> object of an <i>s</i> iterator</p>
