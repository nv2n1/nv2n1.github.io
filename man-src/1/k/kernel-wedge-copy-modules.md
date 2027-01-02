---
title: "kernel-wedge-copy-modules(1)"
name: "kernel-wedge-copy-modules"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-wedge-copy-modules/"
description: "kernel-wedge-copy-modules – install modules into package directories"
---

<p>kernel-wedge-copy-modules – install modules into package directories</p> <h2>SYNOPSIS</h2>
<pre><code>kernel-wedge copy-modules version flavour installedname</code></pre><h2>DESCRIPTION</h2>
<p>Copy modules into the right directories in preparation for building udebs.</p>
<p>Return 1 if a required module is missing, unless $KW_CHECK_NONFATAL is non-empty.</p> <h2>AUTHOR</h2>
<p>Joey Hess</p>
