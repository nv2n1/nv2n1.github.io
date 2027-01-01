---
title: "function::task_dentry_path(3)"
name: "function-task_dentry_path"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-task_dentry_path/"
description: "function::task_dentry_path – get the full dentry path"
---

<p>function::task_dentry_path – get the full dentry path</p> <h2>SYNOPSIS</h2>
<pre><code>    task_dentry_path:string(task:long,dentry:long,vfsmnt:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>task</i></p>
<p>task_struct pointer.</p>
<p><i>dentry</i></p>
<p>direntry pointer.</p>
<p><i>vfsmnt</i></p>
<p>vfsmnt pointer.</p> <h2>DESCRIPTION</h2>
<p>Returns the full dirent name (full path to the root), like the kernel d_path function.</p>
