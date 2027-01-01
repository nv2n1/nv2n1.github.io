---
title: "function::fullpath_struct_path(3)"
name: "function-fullpath_struct_path"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-fullpath_struct_path/"
description: "function::fullpath_struct_path – get the full path"
---

<p>function::fullpath_struct_path – get the full path</p> <h2>SYNOPSIS</h2>
<pre><code>    fullpath_struct_path:string(path:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>path</i></p>
<p>Pointer to “struct path”.</p> <h2>DESCRIPTION</h2>
<p>Returns the full dirent name (full path to the root), like the kernel d_path function.</p>
