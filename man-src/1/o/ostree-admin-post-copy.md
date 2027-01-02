---
title: "ostree-admin-post-copy(1)"
name: "ostree-admin-post-copy"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-admin-post-copy/"
description: "ostree-admin-post-copy – Fix up sysroot after a (file based) copy"
---

<p>ostree-admin-post-copy – Fix up sysroot after a (file based) copy</p> <h2>SYNOPSIS</h2>
<pre><code>ostree admin post-copy [OPTIONS...]</code></pre><h2>DESCRIPTION</h2>
<p>Applies any fixes to a sysroot that are needed after having copyed it file by file. This includes enabling fs-verity to any files that lack it, which can happen if you copy a file.</p> <h2>OPTIONS</h2>
<p><b>--sysroot</b>=&quot;PATH&quot;</p>
<p>Path to the system to use rather than the current one.</p>
