---
title: "function::fullpath_struct_nameidata(3)"
name: "function-fullpath_struct_nameidata"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-fullpath_struct_nameidata/"
description: "function::fullpath_struct_nameidata – get the full nameidata path"
---

<p>function::fullpath_struct_nameidata – get the full nameidata path</p> <h2>SYNOPSIS</h2>
<pre><code>    fullpath_struct_nameidata(nd:)</code></pre><h2>ARGUMENTS</h2>
<p><i>nd</i></p>
<p>Pointer to “struct nameidata”.</p> <h2>DESCRIPTION</h2>
<p>Returns the full dirent name (full path to the root), like the kernel (and systemtap-tapset) d_path function, with a “/”.</p>
