---
title: "function::fullpath_struct_file(3)"
name: "function-fullpath_struct_file"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-fullpath_struct_file/"
description: "function::fullpath_struct_file – get the full path"
---

<p>function::fullpath_struct_file – get the full path</p> <h2>SYNOPSIS</h2>
<pre><code>    fullpath_struct_file:string(task:long,file:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer.</p>
<p><i>file</i></p>
<p>Pointer to “struct file”.</p> <h2>DESCRIPTION</h2>
<p>Returns the full dirent name (full path to the root), like the kernel d_path function.</p>
