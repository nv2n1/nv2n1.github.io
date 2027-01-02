---
title: "Text::Quoted(3)"
name: "text-quoted"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-quoted/"
description: "Text::Quoted – Extract the structure of a quoted mail message"
---

<p>Text::Quoted – Extract the structure of a quoted mail message</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::Quoted;
    my $structure = extract($text);
    # Optionally, customize recognized quote characters:
    Text::Quoted::set_quote_characters( qr/[:]/ );</code></pre><h2>DESCRIPTION</h2>
<p>&quot;Text::Quoted&quot; examines the structure of some text which may contain multiple different levels of quoting, and turns the text into a nested data structure.</p>
<p>The structure is an array reference containing hash references for each paragraph belonging to the same author. Each level of quoting recursively adds another list reference. So for instance, this:</p>

<pre>    &gt; foo
    &gt; # Bar
    &gt; baz
    quux
</pre>
<p>turns into:</p>

<pre>    [
      [
        { text =&gt; 'foo', quoter =&gt; '&gt;', raw =&gt; '&gt; foo' },
        [
            { text =&gt; 'Bar', quoter =&gt; '&gt; #', raw =&gt; '&gt; # Bar' }
        ],
        { text =&gt; 'baz', quoter =&gt; '&gt;', raw =&gt; '&gt; baz' }
      ],
      { empty =&gt; 1 },
      { text =&gt; 'quux', quoter =&gt; '', raw =&gt; 'quux' }
    ];
</pre>
<p>This also tells you about what's in the hash references: &quot;raw&quot; is the paragraph of text as it appeared in the original input; &quot;text&quot; is what it looked like when we stripped off the quotation characters, and &quot;quoter&quot; is the quotation string.</p> <h2>FUNCTIONS</h2> <h3>extract</h3>
<pre>  my $struct = extract($text, \%arg);
</pre>
<p>Takes a single string argument which is the text to extract quote structure from. Returns a nested datastructure as described above.</p>
<p>Second argument is optional: a hashref of options. The only valid argument at present is:</p>

<pre>  no_separators - never mark paragraphs as &quot;separators&quot;
</pre>
<p>Exported by default.</p> <h3>set_quote_characters</h3>
<p>Takes a regex (&quot;qr//&quot;) matching characters that should indicate a quoted line. By default, a very liberal set is used:</p>

<pre>    set_quote_characters(qr/[!#%=|:]/);
</pre>
<p>The character &quot;&gt;&quot; is always recognized as a quoting character.</p>
<p>If &quot;undef&quot; is provided instead of a regex, only &quot;&gt;&quot; will remain as a quote character.</p>
<p>Not exported by default, but exportable.</p> <h3>combine_hunks</h3>
<pre>  my $text = combine_hunks( $arrayref_of_hunks );
</pre>
<p>Takes the output of &quot;extract&quot; and turns it back into text.</p>
<p>Not exported by default, but exportable.</p> <h2>CREDITS</h2>
<p>Most of the heavy lifting is done by a modified version of Damian Conway's &quot;Text::Autoformat&quot;.</p> <h2>AUTHOR</h2>
<p>Best Practical Solutions, LLC &lt;modules@bestpractical.com&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is Copyright (c) 2004-2015 by Best Practical Solutions, LLC</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
