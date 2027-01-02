---
title: "tmxuniq(1)"
name: "tmxuniq"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmxuniq/"
description: "tmxuniq – removes duplicated translation units from TMXs"
---

<p>tmxuniq – removes duplicated translation units from TMXs</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code> tmxuniq [options] -l=en:pt tmx1 ...</code></pre><h2>DESCRIPTION</h2>
<p>Removes duplicated translation units from a set of TMX (Translation Memory eXange format).</p> <h2>OPTIONS</h2>
<pre> -id  -- insert a uniq id property in each TU
 -dig -- insert a digest property in each TU
 -tok -- tokenize/normalize text
 -o=out.tmx -- (with 1 argument) redefine output (default = input._)
</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-perl/">perl</a></b>(1).</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
