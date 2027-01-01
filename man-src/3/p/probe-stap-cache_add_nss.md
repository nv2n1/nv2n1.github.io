---
title: "probe::stap.cache_add_nss(3)"
name: "probe-stap-cache_add_nss"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-stap-cache_add_nss/"
description: "probe::stap.cache_add_nss – Add NSS (Network Security Services) information to cache"
---

<p>probe::stap.cache_add_nss – Add NSS (Network Security Services) information to cache</p> <h2>SYNOPSIS</h2>
<pre><code>stap.cache_add_nss </code></pre><h2>VALUES</h2>
<p><i>source_path</i></p>
<p>the path the .sgn file is coming from (incl filename)</p>
<p><i>dest_path</i></p>
<p>the path the .sgn file is coming from (incl filename)</p> <h2>DESCRIPTION</h2>
<p>Fires just before the file is actually moved. Note: stap must compiled with NSS support; if moving the kernel module fails, this probe will not fire.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::stap_staticmarkers</i>(3stap)</p>
