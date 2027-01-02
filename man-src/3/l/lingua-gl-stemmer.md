---
title: "Lingua::GL::Stemmer(3)"
name: "lingua-gl-stemmer"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lingua-gl-stemmer/"
description: "Lingua::GL::Stemmer – Galician Stemmer"
---

<p>Lingua::GL::Stemmer – Galician Stemmer</p> <h2>SYNOPSIS</h2>
<pre><code>  use Lingua::GL::Stemmer;
  Lingua::GL::Stemmer::stem(\@words);
  # or
  Lingua::GL::Stemmer::stem(@words);</code></pre><h2>DESCRIPTION</h2>
<p>Galician is an endangered language spoken in northwest region of Spain. Galician is morphologically similar to Portuguese but phonetics differs greatly. Due to the morphological similarity between Portuguese and Galician, Portuguese stemming algorithm can be adopted to stem Galician texts.</p>
<p>See Lingua::PT::Stemmer for a sketch of the stemming algorithm, and &lt;http://bvg.udc.es/recursos_lingua/stemming.html&gt; for stemming rules.</p> <h2>SEE ALSO</h2>
<p>Lingua::PT::Stemmer</p>
<p>Stemming rules &lt;http://bvg.udc.es/recursos_lingua/stemming.html&gt;</p> <h2>COPYRIGHT</h2>
<p>xern &lt;xern@cpan.org&gt;</p>
<p>This module is free software; you can redistribute it or modify it under the same terms as Perl itself.</p>
