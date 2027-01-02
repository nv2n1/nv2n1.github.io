---
title: "kernel-wedge-find-dups(1)"
name: "kernel-wedge-find-dups"
section: "1"
letter: "k"
url: "/docs/linux/man/1-kernel-wedge-find-dups/"
description: "kernel-wedge-find-dups – find duplicate modules in package directories"
---

<p>kernel-wedge-find-dups – find duplicate modules in package directories</p> <h2>SYNOPSIS</h2>
<pre><code>kernel-wedge find-dups kernel-name</code></pre><h2>DESCRIPTION</h2>
<p>Find duplicate modules. Pass the kernel name.</p>
<p>Return 1 if any duplicates are found, unless $KW_CHECK_NONFATAL is non-empty or the configuration file 'ignore-dups' exists.</p> <h2>AUTHOR</h2>
<p>Joey Hess</p>
