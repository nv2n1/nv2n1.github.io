---
title: "dh_python3-ply(1)"
name: "dh_python3-ply"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dh_python3-ply/"
description: "dh_python3-ply – generate versioned dependencies on python3-ply"
---

<p>dh_python3-ply – generate versioned dependencies on python3-ply</p> <h2>SYNOPSIS</h2>
<pre><code>dh_python3-ply [--dependency-field dependencyfield] [debhelper options] file...</code></pre><h2>DESCRIPTION</h2>
<p><b>dh_python3-ply</b> is a debhelper program that is responsible for generating the <b>python3-ply:Depends</b> substitutions and adding them to substvars files.</p>
<p>The program will look only at Python3 modules that are explicitly provided as its arguments, and will use this information to generate a strict versioned dependency on <b>python3-ply</b>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--dependency-field</b> <i>dependencyfield</i></dt> 
<dd>Use <b>python3-ply:</b><i>dependencyfield</i> substitution variable instead of <b>python3-ply:Depends</b>.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is not a part of debhelper, but it is meant to be used together with it.</p> <h2>AUTHOR</h2>
<p>Jakub Wilk &lt;jwilk@debian.org&gt;</p>
