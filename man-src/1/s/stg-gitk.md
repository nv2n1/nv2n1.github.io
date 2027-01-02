---
title: "stg-gitk(1)"
name: "stg-gitk"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-gitk/"
description: "stg-gitk – graphically display an StGit stack in gitk"
---

<p>stg-gitk – graphically display an StGit stack in gitk</p> <h2>SYNOPSIS</h2>
<pre><code>stg-gitk [--refs] [branches|--all] [-- gitk-args]</code></pre><h2>DESCRIPTION</h2>
<p><b>stg-gitk</b> launches <b><a href="/docs/linux/man/1-gitk/">gitk</a></b>(1) to display StGit branches and stacks without the clutter of internal patch-log references.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--refs</b></dt> 
<dd>Include StGit reference names in the display.</dd> 
<dt><b>--all</b></dt> 
<dd>Display all branches.</dd> 
<dt><b>--</b><i> gitk-args</i></dt> 
<dd>Pass remaining arguments directly to <b><a href="/docs/linux/man/1-gitk/">gitk</a></b>(1).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stg/">stg</a></b>(1), <b><a href="/docs/linux/man/1-gitk/">gitk</a></b>(1)</p>
