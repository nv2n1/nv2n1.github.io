---
title: "mkcomdepend(1)"
name: "mkcomdepend"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkcomdepend/"
description: "mkcomdepend – generate Makefile dependencies from scripts."
---

<p>mkcomdepend – generate Makefile dependencies from scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>mkcomdepend build.sh</code></pre><h2>DESCRIPTION</h2>
<p>Extracts dependencies from scripts. Takes all variables starting with INPUT, OUTPUT and OUTDIR, enclosed in:</p>
<p>#BEGIN DEPEND</p>
<p>...</p>
<p>#END DEPEND</p>
<p>mkcomdepend attempts to evaluate expressions enclosed in $(...).</p> <h2>RESOURCES</h2>
<p>Homepage and issue tracker: https://projects.ibt.lt/repositories/projects/mkdepend</p> <h2>LICENSE</h2>
<p>mkcomdepend is released under BSD-3-Clause license.</p>
