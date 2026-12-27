---
title: "git-lfs-update(1)"
name: "git-lfs-update"
section: "1"
letter: "g"
url: "/docs/linux/man/1-git-lfs-update/"
description: "git-lfs-update – Update Git hooks"
---

<p>git-lfs-update – Update Git hooks</p> <h2>SYNOPSIS</h2>
<pre><code>git lfs update [--manual | --force]</code></pre><h2>DESCRIPTION</h2>
<p>Updates the Git hooks used by Git LFS. Silently upgrades known hook contents. If you have your own custom hooks you may need to use one of the extended options below.</p> <h2>OPTIONS</h2>
<p>-m, --manual</p>
<p>Print instructions for manually updating your hooks to include git-lfs functionality. Use this option if git lfs update fails because of existing hooks and you want to retain their functionality.</p>
<p>-f, --force</p>
<p>Forcibly overwrite any existing hooks with git-lfs hooks. Use this option if git lfs update fails because of existing hooks but you don’t care about their current contents.</p> <h2>SEE ALSO</h2>
<p>Part of the git-lfs(1) suite.</p>
