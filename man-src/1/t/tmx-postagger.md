---
title: "tmx-POStagger(1)"
name: "tmx-postagger"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmx-postagger/"
description: "tmx-POStagger – POStaggers translation units on a tmx file."
---

<p>tmx-POStagger – POStaggers translation units on a tmx file.</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>SYNOPSIS</h2>
<pre><code>   tmx-POStagger file.tmx      # creates pos_file.tmx
   tmx-POStagger -o=out.tmx file.tmx
        -ner    ... tags multiword named entities
        -dates
        -compact</code></pre><h2>DESCRIPTION</h2>
<p>Although this script is bundled in &quot;XML::TMX&quot;, it has a soft dependency on &quot;Lingua::FreeLing3&quot;. Soft means that the dependency is not ensured at install time, and other features of the module can still be used without &quot;Lingua::FreeLing3&quot;. Nevertheless, if you want to use this tool you should install that module.</p>
<p>At the moment the supported languages are the same as supported by FreeLing3: English, Spanish, Russian, Portuguese and Italian.</p>
<p>It your TMX file includes any other language, they will be maintained without a change. This behavior can change in the future, as a basic regexp based POStaggerr might be implemented.</p> <h3>Options</h3>
<p>-ner -- groups Proper names with tag &quot;mwe&quot;</p>

<pre>   which     which    WDT
   includes  include  VBZ
   &lt;mwe lema=&quot;edward_cole&quot; pos=&quot;NP00000&quot;&gt;
   Edward          
   Cole
   &lt;/mwe&gt;
</pre>
<p>-compact</p>
<p>-dates</p> <h2>SEE ALSO</h2>
<p>XML::TMX, Lingua::FreeLing3</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
