---
title: "tmxclean(1)"
name: "tmxclean"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmxclean/"
description: "tmxclean – Simple tool to clean TMX files"
---

<p>tmxclean – Simple tool to clean TMX files</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>  $ tmx-clean file.tmx
    -junk     remove if one of the languages just have junk (def: True)
    -eq       remove if seg(l1) = seg(l2)
    -len      remove if len(li) &gt; 50 ∧ len(lj) &gt; 2len(li)
    -output=out.tmx
    -v, -verbose
    -all             same as -junk -eq -len</code></pre><h2>DESCRIPTION</h2>
<p>Removes the translation units (TU) that</p>

<pre> 1. have no letters...  (unless -junk=0)
 2. seg(L1) = seg(L2)   (if -eq)
</pre> <h2>SEE ALSO</h2>
<p>XML::TMX</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
