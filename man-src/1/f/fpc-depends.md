---
title: "fpc-depends(1)"
name: "fpc-depends"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fpc-depends/"
description: "fpc-depends – calculates free pascal dependencies"
---

<p>fpc-depends – calculates free pascal dependencies</p> <h2>SYNOPSIS</h2>
<pre><code>fpc-depends [debhelper options]</code></pre><h2>DESCRIPTION</h2>
<p>fpc-depends is a debhelper-like program that is responsible for generating the ${fpc-abi:Depends} substitutions and adding them to substvars files.</p>
<p>If you use this program, your package must build-depend on fp-utils (&gt;= 2.4.2-1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-debhelper/">debhelper</a></b>(7)</p>
<p>This program is not part of debhelper.</p> <h2>AUTHOR</h2>
<p>Torsten Werner &lt;twerner@debian.org&gt;</p>
<p>Most ideas borrowed from octave-depends by Rafael Laboissiere &lt;rafael@debian.org&gt;.</p>
