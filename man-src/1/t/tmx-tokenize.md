---
title: "tmx-tokenize(1)"
name: "tmx-tokenize"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmx-tokenize/"
description: "tmx-tokenize – Tokenizes translation units on a tmx file."
---

<p>tmx-tokenize – Tokenizes translation units on a tmx file.</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>   tmx-tokenize file.tmx  # creates t_file.tmx
   tmx-tokenize -o=out.tmx file.tmx</code></pre><h2>DESCRIPTION</h2>
<p>Although this script is bundled in &quot;XML::TMX&quot;, it has a soft dependency on &quot;Lingua::FreeLing3&quot;. Soft means that the dependency is not ensured at install time, and other features of the module can still be used without &quot;Lingua::FreeLing3&quot;. Nevertheless, if you want to use this tool you should install that module.</p>
<p>At the moment the supported languages are the same as supported by FreeLing3: English, Spanish, Russian, Portuguese and Italian.</p>
<p>It your TMX file includes any other language, they will be maintained without a change. This behavior can change in the future, as a basic regexp based tokenizer might be implemented.</p> <h2>SEE ALSO</h2>
<p>XML::TMX, Lingua::FreeLing3</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
