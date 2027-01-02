---
title: "tmxsplit(1)"
name: "tmxsplit"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmxsplit/"
description: "tmxsplit – Splits a TMX file several files, one for each language"
---

<p>tmxsplit – Splits a TMX file several files, one for each language</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code> tmxsplit f.tmx f2.tmx ...
 tmxsplit -twente f.tmx</code></pre><h2>DESCRIPTION</h2>
<p>splits a TMX file in several files (one per language) and puts a tag &quot;tu id=...&quot; in each translation unit.</p>
<p>The names for output files is based on the first tmx file supplied.</p> <h2>Options</h2>
<pre> -twente  -- makes a format compatible with twente-aligner
 -latin1  -- a make latin1-encoded output
 -utf8    -- a make   utf8-encoded output
 -q       -- don't print filenames and &quot;.&quot;
 -cutmaxlen=n -- cut translations by the n character
</pre> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
