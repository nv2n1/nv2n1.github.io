---
title: "stg-k(1)"
name: "stg-k"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stg-k/"
description: "stg-k – execute an StGit command while preserving local changes"
---

<p>stg-k – execute an StGit command while preserving local changes</p> <h2>SYNOPSIS</h2>
<pre><code>stg-k command [args...]</code></pre><h2>DESCRIPTION</h2>
<p><b>stg-k</b> saves any uncommitted local changes into a temporary StGit patch, executes the given <b><a href="/docs/linux/man/1-stg/">stg</a></b>(1) command, and then restores the local changes from the saved patch. This makes <b>stg-k pop</b> behave like <b>stg pop -k</b> but more reliably.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-stg/">stg</a></b>(1), <b>stg-unnew</b>(1)</p>
