---
title: "nvme_mi_create_root(2)"
name: "nvme_mi_create_root"
section: "2"
letter: "n"
url: "/docs/linux/man/2-nvme_mi_create_root/"
description: "nvme_mi_create_root – Create top-level MI (root) handle."
---

<p>nvme_mi_create_root – Create top-level MI (root) handle.</p> <h2>SYNOPSIS</h2>
<pre><code>nvme_root_t nvme_mi_create_root (FILE *fp , int log_level );</code></pre><h2>ARGUMENTS</h2>
<dl> 
<dt>fp</dt> 
<dd>File descriptor for logging messages</dd> 
<dt>log_level</dt> 
<dd>Logging level to use</dd>
</dl> <h2>DESCRIPTION</h2>
<p>Create the top-level (library) handle for creating subsequent endpoint objects. Similar to <b>nvme_create_root</b>, but we provide this to allow linking without the core libnvme.</p>
<p>See <i>nvme_create_root</i>.</p> <h2>RETURN</h2>
<p>new root object, or NULL on failure.</p>
