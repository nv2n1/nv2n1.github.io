---
title: "Data::TableReader::Decoder::TSV(3)"
name: "data-tablereader-decoder-tsv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder-tsv/"
description: "Data::TableReader::Decoder::TSV – Access rows of a tab-delimited text file"
---

<p>Data::TableReader::Decoder::TSV – Access rows of a tab-delimited text file</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>This module is a simple subclass of Data::TableReader::Decoder::CSV which supplies these defaults for the parser:</p>

<pre>  parser =&gt; { 
    binary =&gt; 1,
    allow_loose_quotes =&gt; 1,
    sep_char =&gt; &quot;\t&quot;,
    escape_char =&gt; undef,
    auto_diag =&gt; 2,
  }
</pre> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
