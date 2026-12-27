---
title: "git-lfs-ext(1)"
name: "git-lfs-ext"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-ext/"
description: "git-lfs-ext – View extension details"
---

<p>git-lfs-ext – View extension details</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs ext list [&lt;name&gt;...]</code></pre><h2>DESCRIPTION</h2>
<p>Git LFS extensions enable the manipulation of files streams during smudge and clean.</p> <h2>EXAMPLES</h2>
<p>•List details for all extensions</p> <pre>$ git lfs ext
$ git lfs ext list</pre> 
<p>•List details for the specified extensions</p> <pre>$ git lfs ext list 'foo' 'bar'</pre> <h2>SEE ALSO</h2>
<p>Part of the git-lfs(1) suite.</p>
