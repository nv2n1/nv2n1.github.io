---
title: "tmx-explode(1)"
name: "tmx-explode"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmx-explode/"
description: "tmx-explode – Explodes tmx files in a file per language"
---

<p>tmx-explode – Explodes tmx files in a file per language</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>   tmx-explode foo.tmx bar.tmx
   # if foo.tmx and bar.tmx have only PT and EN languages, you will get
   #  \-EN
   #     \-- foo
   #     \-- bar
   #  \-PT
   #     \-- foo
   #     \-- bar</code></pre><h2>DESCRIPTION</h2>
<p>Explodes a set of tmx files, creating a folder per language, and a file per tmx file.</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
