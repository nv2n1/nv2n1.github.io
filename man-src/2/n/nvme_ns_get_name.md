---
title: "nvme_ns_get_name(2)"
name: "nvme_ns_get_name"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_ns_get_name/"
description: "nvme_ns_get_name – sysfs name of a namespace"
---

<p>nvme_ns_get_name – sysfs name of a namespace</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_ns_get_name (nvme_ns_t n );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>n</dt> 
<dd>Namespace instance</dd>
</dl> <h2>RETURN</h2>
<p>sysfs name of <i>n</i></p>
