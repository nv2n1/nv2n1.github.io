---
title: "tmx2tmx(1)"
name: "tmx2tmx"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tmx2tmx/"
description: "tmx2tmx – Utility to convert and filter TMX files"
---

<p>tmx2tmx – Utility to convert and filter TMX files</p> <h2>VERSION</h2>
<p>version 0.39</p> <h2>DESCRIPTION</h2>
<p>This utility processes TMX documents and return TMX documents. Tasks done with this utility include conversion between TMX versions and TMX cleaning.</p> <h3>TRADOS conversion</h3>
<p>As you maybe know, TRADOS is a company producing computer software for translators. It includes WorkBench which imports TMX files. Unfortunately, the version I used do not import TMX version 1.4.</p>
<p>This process is done using the switch &quot;-toTrados&quot;:</p>

<pre>  tmx2tmx -toTrados file.tmx &gt; trados.tmx
</pre> <h3>TMX Cleaning</h3>
<p>Specially when translation memories are created from anotated text, or extracted directly from the Internet using any automatic method. This switch is used to remove junk in translation units.</p>
<p>This option tries to remove junk from TMX files, like empty pairs where one of the sides is empty, or removing other junk type.</p>
<p>Use it this way:</p>

<pre>   tmx2tmx -clean file.tmx &gt; file2.tmx
</pre> <h3>Concatenating TMX</h3>
<pre>   tmx2tmx -cat file1.tmx ... filen.tmx &gt; file.tmx
   ls | grep '.tmx$' | tmx2tmx -cat &gt; file.tmx
</pre> <h3>Select languages</h3>
<p>Select a bunch of languages:</p>

<pre>    tmx2tmx -select=PT,EN,FR huge.tmx &gt; pt-en-fr.tmx
</pre> <h2>SYNOPSYS</h2>
<pre>  tmx2tmx -cat file1.tmx ... filen.tmx &gt; file.tmx
  tmx2tmx -toTrados file1.tmx &gt; file2.tmx
  tmx2tmx -clean file1.tmx &gt; file2.tmx
  tmx2tmx -select=PT,EN multilingual.tmx &gt; pt-en.tmx
</pre> <h2>SEE ALSO</h2>
<p>tmx2html, po2tmx, XML::TMX</p> <h2>AUTHORS</h2>
<ul> <li>Alberto Simões &lt;ambs@cpan.org&gt;</li> <li>José João Almeida &lt;jj@di.uminho.pt&gt;</li>
</ul> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2010-2017 by Projeto Natura &lt;natura@di.uminho.pt&gt;.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
