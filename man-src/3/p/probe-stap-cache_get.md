---
title: "probe::stap.cache_get(3)"
name: "probe-stap-cache_get"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-cache_get/"
description: "probe::stap.cache_get – Found item in stap cache"
---

<p>probe::stap.cache_get – Found item in stap cache</p> <h2>SYNOPSIS</h2>
<pre><code>stap.cache_get </code></pre><h2>VALUES</h2>
<p><i>module_path</i></p>
<p>the path of the .ko kernel module file</p>
<p><i>source_path</i></p>
<p>the path of the .c source file</p> <h2>DESCRIPTION</h2>
<p>Fires just before the return of get_from_cache, when the cache grab is successful.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
