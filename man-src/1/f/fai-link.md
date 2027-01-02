---
title: "fai-link(1)"
name: "fai-link"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-link/"
description: "fai-link – create symlink idempotent"
---

<p>fai-link – create symlink idempotent</p> <h2>SYNOPSIS</h2>
<pre><code>fai-link SOURCE TARGET</code></pre><h2>DESCRIPTION</h2>
<p>Check if a symlink from SOURCE to TARGET already exists and do nothing if it's already the same symlink. If $target is defined, use it as prefix for SOURCE. If $verbose is set, the command prints if no change is to be made. The order of the arguments are different to the <a href="/docs/linux/man/1-ln/">ln</a>(1) command.</p> <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). See the FAI manual for more information on how to use fai-monitor. The FAI homepage is https://fai-project.org.</p> <h2>AUTHOR</h2>
<p>Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
