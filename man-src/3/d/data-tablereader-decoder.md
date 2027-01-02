---
title: "Data::TableReader::Decoder(3)"
name: "data-tablereader-decoder"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder/"
description: "Data::TableReader::Decoder – Base class for table decoders"
---

<p>Data::TableReader::Decoder – Base class for table decoders</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>This is an abstract base class describing the API for decoders.</p>
<p>A decoder's job is to iterate table rows of a file containing tabular data. If a file provides multiple tables of data (such as worksheets, or &lt;TABLE&gt; tags) then the decode should also support the &quot;next_dataset&quot; method.</p> <h2>ATTRIBUTES</h2> <h3>filename</h3>
<p>Set by TableReader. Useful for logging.</p> <h3>file_handle</h3>
<p>Set by TableReader. This is what the iterator should parse.</p> <h2>METHODS</h2> <h3>iterator</h3>
<p>This must be implemented by the subclass, to return an instance of Data::TableReader::Iterator. The iterator should return an arrayref each time it is called, and accept one optional argument of a &quot;slice&quot; needed from the record. All decoder iterators return arrayrefs, so the slice should be an arrayref of column indicies equivalent to the perl syntax</p>

<pre>  @row[@$slice]
</pre> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
