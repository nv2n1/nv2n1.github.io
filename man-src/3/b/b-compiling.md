---
title: "B::Compiling(3)"
name: "b-compiling"
section: "3"
letter: "b"
url: "/docs/linux/man/3-b-compiling/"
description: "B::Compiling – Expose PL_compiling to perl"
---

<p>B::Compiling – Expose PL_compiling to perl</p> <h2>SYNOPSIS</h2>
<pre><code>    use B::Compiling;
    BEGIN {
        warn "currently compiling ", PL_compiling-&gt;file;
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module exposes the perl interpreter's PL_compiling variable to perl.</p> <h2>FUNCTIONS</h2> <h3>PL_compiling</h3>
<p>This function returns a &quot;B::COP&quot; object representing PL_compiling. It's exported by default. See B for documentation on how to use the returned &quot;B::COP&quot;.</p> <h2>SEE ALSO</h2>
<p>B</p> <h2>AUTHOR</h2>
<p>Florian Ragwitz &lt;rafl@debian.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2015 by Florian Ragwitz.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
