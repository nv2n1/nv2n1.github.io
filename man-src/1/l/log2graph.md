---
title: "log2graph(1)"
name: "log2graph"
section: "1"
letter: "l"
url: "/docs/linux/man/1-log2graph/"
description: "log2graph – plain text log file into a binary scangraph"
---

<p>log2graph – plain text log file into a binary scangraph</p> <h2>SYNOPSIS</h2>
<pre><code>log2graph [ InputFile.log OutputFile.graph ]</code></pre><h2>DESCRIPTION</h2>
<p>This tool converts a plain text log file into a binary scangraph file which can be used in Octomap.</p>
<p>The log file needs to be in the format of: NODE x y z roll pitch yaw</p>
<p>x y z</p>
<p>x y z</p>
<p>...</p>
<p>NODE x y z roll pitch yaw</p>
<p>x y z ...</p>
<p>Lines starting with '#' or empty lines are ignored.</p>
