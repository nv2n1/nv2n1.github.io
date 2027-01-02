---
title: "Data::TableReader::Decoder::Mock(3)"
name: "data-tablereader-decoder-mock"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder-mock/"
description: "Data::TableReader::Decoder::Mock – Decoder that returns supplied data without decoding anything"
---

<p>Data::TableReader::Decoder::Mock – Decoder that returns supplied data without decoding anything</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>SYNOPSIS</h2>
<pre><code>    decoder =&gt; {
      CLASS =&gt; 'Mock',
      datasets =&gt; [
        [ # Data Set 0
           [ 1, 2, 3, 4, 5 ],
           ...
        ],
        [ # Data Set 1
           [ 1, 2, 3, 4, 5 ],
           ...
        ],
      ]
    }</code></pre><p>or</p><pre><code>    decoder =&gt; {
      CLASS =&gt; 'Mock',
      table =&gt; [
         [ 1, 2, 3, 4, 5 ],
         ...
      ],
    }</code></pre><p>This doesn't actually decode anything; it just returns verbatim rows of data from arrayrefs that you supply. You can provide one or multiple tables. The 'table' constructor parameter is an alias for "datasets[0]".</p><h2>ATTRIBUTES</h2>
<p>See attributes from parent class: Data::TableReader::Decoder.</p> <h3>datasets</h3>
<p>The verbatim data which will be returned by the iterator. This can be an array of tables, or one table itself. A table must be composed of arrayrefs, and the cells of the table cannot themselves be arrayrefs.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
