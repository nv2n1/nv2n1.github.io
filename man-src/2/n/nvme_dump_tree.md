---
title: "nvme_dump_tree(2)"
name: "nvme_dump_tree"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_dump_tree/"
description: "nvme_dump_tree – Dump internal object tree"
---

<p>nvme_dump_tree – Dump internal object tree</p> <h2>SYNOPSIS</h2>
<pre><code>int nvme_dump_tree (nvme_root_t r );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>r</dt> 
<dd>nvme_root_t object</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Prints the internal object tree in JSON format to stdout.</p> <h2>RETURN</h2>
<p>0 on success, -1 on failure.</p>
