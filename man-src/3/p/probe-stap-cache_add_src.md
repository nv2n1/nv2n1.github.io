---
title: "probe::stap.cache_add_src(3)"
name: "probe-stap-cache_add_src"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-cache_add_src/"
description: "probe::stap.cache_add_src – Adding C code translation to cache"
---

<p>probe::stap.cache_add_src – Adding C code translation to cache</p> <h2>SYNOPSIS</h2>
<pre><code>stap.cache_add_src </code></pre><h2>VALUES</h2>
<p><i>source_path</i></p>
<p>the path the .c file is coming from (incl filename)</p>
<p><i>dest_path</i></p>
<p>the path the .c file is going to (incl filename)</p> <h2>DESCRIPTION</h2>
<p>Fires just before the file is actually moved. Note: if moving the kernel module fails, this probe will not fire.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
