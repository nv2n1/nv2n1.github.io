---
title: "nvme_create_root(2)"
name: "nvme_create_root"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_create_root/"
description: "nvme_create_root – Initialize root object"
---

<p>nvme_create_root – Initialize root object</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_root_t nvme_create_root (FILE *fp , int log_level );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fp</dt> 
<dd>File descriptor for logging messages</dd> 
<dt>log_level</dt> 
<dd>Logging level to use</dd>
</dl> <h2>RETURN</h2>
<p>Initialized <i>nvme_root_t</i> object</p>
