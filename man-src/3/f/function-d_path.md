---
title: "function::d_path(3)"
name: "function-d_path"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-d_path/"
description: "function::d_path – get the full nameidata path"
---

<p>function::d_path – get the full nameidata path</p> <h2>SYNOPSIS</h2>
<pre><code>    d_path:string(nd:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>nd</i></p>
<p>Pointer to nameidata.</p> <h2>DESCRIPTION</h2>
<p>Returns the full dirent name (full path to the root), like the kernel d_path function.</p>
