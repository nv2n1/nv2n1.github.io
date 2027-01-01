---
title: "probe::stap.cache_clean(3)"
name: "probe-stap-cache_clean"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-cache_clean/"
description: "probe::stap.cache_clean – Removing file from stap cache"
---

<p>probe::stap.cache_clean – Removing file from stap cache</p> <h2>SYNOPSIS</h2>
<pre><code>stap.cache_clean </code></pre><h2>VALUES</h2>
<p><i>path</i></p>
<p>the path to the .ko/.c file being removed</p> <h2>DESCRIPTION</h2>
<p>Fires just before the call to unlink the module/source file.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
