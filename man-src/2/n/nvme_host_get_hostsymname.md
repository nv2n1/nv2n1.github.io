---
title: "nvme_host_get_hostsymname(2)"
name: "nvme_host_get_hostsymname"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_host_get_hostsymname/"
description: "nvme_host_get_hostsymname – Get the host's symbolic name"
---

<p>nvme_host_get_hostsymname – Get the host's symbolic name</p> <h2>SYNOPSIS</h2>
<pre><code>const char * nvme_host_get_hostsymname (nvme_host_t h );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>h</dt> 
<dd>Host for which the symbolic name should be returned.</dd>
</dl> <h2>RETURN</h2>
<p>The symbolic name or NULL if a symbolic name hasn't been configure.</p>
