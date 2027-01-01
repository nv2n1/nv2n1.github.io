---
title: "nvme_paths_filter(2)"
name: "nvme_paths_filter"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_paths_filter/"
description: "nvme_paths_filter – Filter for paths"
---

<p>nvme_paths_filter – Filter for paths</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_paths_filter (const struct dirent *d );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>d</dt> 
<dd>dirent to check</dd>
</dl> <h2>RETURN</h2>
<p>1 if <i>d</i> matches, 0 otherwise</p>
