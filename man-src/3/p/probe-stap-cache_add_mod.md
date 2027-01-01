---
title: "probe::stap.cache_add_mod(3)"
name: "probe-stap-cache_add_mod"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-cache_add_mod/"
description: "probe::stap.cache_add_mod – Adding kernel instrumentation module to cache"
---

<p>probe::stap.cache_add_mod – Adding kernel instrumentation module to cache</p> <h2>SYNOPSIS</h2>
<pre><code>stap.cache_add_mod </code></pre><h2>VALUES</h2>
<p><i>source_path</i></p>
<p>the path the .ko file is coming from (incl filename)</p>
<p><i>dest_path</i></p>
<p>the path the .ko file is going to (incl filename)</p> <h2>DESCRIPTION</h2>
<p>Fires just before the file is actually moved. Note: if moving fails, cache_add_src and cache_add_nss will not fire.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
