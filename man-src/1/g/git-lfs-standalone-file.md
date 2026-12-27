---
title: "git-lfs-standalone-file(1)"
name: "git-lfs-standalone-file"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-standalone-file/"
description: "git-lfs-standalone-file – Standalone transfer adapter for file URLs"
---

<p>git-lfs-standalone-file – Standalone transfer adapter for file URLs</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs standalone-file</code></pre><h2>DESCRIPTION</h2>
<p>Provides a standalone transfer adapter for file URLs (local paths).</p>
<p>By default, Git LFS requires the support of an HTTP server to implement the Git LFS protocol. However, this tool allows the use of URLs starting with <i></i> &lt;file:///&gt;<i></i> <i>(that is, those representing local paths) in addition.</i> <i>Configuration is not necessary; Git LFS handles this internally.</i></p>
<p>When invoked, this tool speaks JSON on input and output as a standalone transfer adapter. It is not intended for use by end users.</p> <h2>SEE ALSO</h2>
<p>Part of the git-lfs(1) suite.</p>
