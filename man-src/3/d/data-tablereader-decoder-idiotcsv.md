---
title: "Data::TableReader::Decoder::IdiotCSV(3)"
name: "data-tablereader-decoder-idiotcsv"
section: "3"
letter: "d"
url: "/docs/linux/man/3-data-tablereader-decoder-idiotcsv/"
description: "Data::TableReader::Decoder::IdiotCSV – Access rows of a badly formatted comma-delimited text file"
---

<p>Data::TableReader::Decoder::IdiotCSV – Access rows of a badly formatted comma-delimited text file</p> <h2>VERSION</h2>
<p>version 0.021</p> <h2>DESCRIPTION</h2>
<p>This decoder is like ::Decoder::CSV, but can additionally parse the garbage resulting from those special people who write &quot;CSV Export&quot; code that looks like</p>

<pre>  print join(&quot;,&quot;, map qq{&quot;$_&quot;}, @record).&quot;\n&quot;;
</pre>
<p>(or rather, the equivalent code in Visual Basic or PHP which is what they're probably using) regardless of their data containing quote characters or newlines, resulting in garbage like:</p>

<pre>  &quot;First Name&quot;,&quot;Last Name&quot;,&quot;email&quot;
  &quot;Joseph &quot;Joe&quot;,&quot;Smith&quot;,&quot;&quot;Smith, Joe&quot; &lt;jsmith@example.com&gt;&quot;
</pre>
<p>This can actually be processed by (recent versions of) the Text::CSV module with the following configuration:</p>

<pre>  {
    binary =&gt; 1,
    allow_loose_quotes =&gt; 1,
    allow_whitespace =&gt; 1,
    escape_char =&gt; undef,
  }
</pre>
<p>And so this module is simply a subclass of Data::TableReader::Decoder::CSV which provides those defaults to the parser.</p>
<p>How does the parsing work though? Well, some guesswork and patterns. It's not super reliable, and you should always complain loudly to whoever generated that data, unless they're a much larger company than you and would never listen, or went out of business a while back, in which case you can justify using this module in production.</p> <h2>AUTHOR</h2>
<p>Michael Conrad &lt;mike@nrdvana.net&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2024 by Michael Conrad.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
