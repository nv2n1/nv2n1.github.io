---
title: "tmxgrep(1)"
name: "tmxgrep"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmxgrep/"
description: "tmxgrep – grep translation units in a TMX file"
---

<p>tmxgrep – grep translation units in a TMX file</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code> tmxgrep patt file.tmx
 options:
   -max=300    -- extract up to 300 TU (def=500)
   -max=0      -- all matches
   -all        -- all matches
   -a          -- annotate matches with '=(...)='
   -a=xx       -- annotate matches with '&lt;xx&gt;...&lt;/xx&gt;'
   -o=out.tmx  -- define output file (defaut= STDOUT)
   -n          -- print original TU number (eg: &lt;tu n="35"&gt;)
   -i          -- ignore case
   -w          -- whole words
   -pdf        -- output is transformed in a PDF file and show
   -html       -- output is transformed in a HTML file and show
   -html=chromium  -- idem and show it with chromium (def:firefox)</code></pre><p>Where patt can be:</p><pre><code>  RegExp
  l1:RegExp
  l1:RegExp;l2:RegExp</code></pre><h2>DESCRIPTION</h2>
<p>Creates a TMX file with the translation units that macth the provided regular expression.</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
