---
title: "mdex_basedir(3)"
name: "mdex_basedir"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mdex_basedir/"
description: "mdex_basedir – set base directory for multicast index"
---

<p>mdex_basedir – set base directory for multicast index</p> <h2>LIBRARY</h2>
<p>Librecast library (<i>liblibrecast</i>, <i>-llibrecast</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;librecast/mdex.h&gt;
void mdex_basedir(mdex_t *mdex, char *basedir);</code></pre><p>Compile and link with -llibrecast.</p><h2>DESCRIPTION</h2>
<p>The <b>mdex_basedir</b> function sets the base directory for <i>mdex</i> to <i>basedir</i>. This will be stripped from the the beginning of all files added to the index with <b>mdex_addfile</b>(3).</p> <h2>RETURN VALUE</h2>
<p>The <b>mdex_basedir</b>() function returns no value.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><b>mdex_init</b>(3), <b>mdex_free</b>(3), <b>mdex_get</b>(3), <b>mdex_put</b>(3), <b>mdex_del</b>(3), <b>lc_share</b>(3)</p>
