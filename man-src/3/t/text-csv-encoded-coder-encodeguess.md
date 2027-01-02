---
title: "Text::CSV::Encoded::Coder::EncodeGuess(3)"
name: "text-csv-encoded-coder-encodeguess"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-csv-encoded-coder-encodeguess/"
description: "Text::CSV::Encoded::Coder::EncodeGuess – Text::CSV::Encoded coder class using Encode::Guess"
---

<p>Text::CSV::Encoded::Coder::EncodeGuess – Text::CSV::Encoded coder class using Encode::Guess</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>    use Text::CSV::Encoded  coder_class =&gt; 'Text::CSV::Encoded::Coder::EncodeGuess';
    use Spreadsheet::ParseExcel;
    
    my $csv = Text::CSV::Encoded-&gt;new();
    
    $csv-&gt;encoding( ['ucs2', 'ascii'] ); # guessing ucs2 or ascii?
    $csv-&gt;encoding_to_combine('shiftjis');
    
    my $excel = Spreadsheet::ParseExcel::Workbook-&gt;Parse( $file );
    my $sheet = $excel-&gt;{Worksheet}-&gt;[0];
    
    for my $row ( $sheet-&gt;{MinRow} .. $sheet-&gt;{MaxRow} ) {
        my @fields;
        
        for my $col ( $sheet-&gt;{MinCol} ..  $sheet-&gt;{MaxCol} ) {
            my $cell = $sheet-&gt;{Cells}[$row][$col];
            push @fields, $cell-&gt;{Val};
        }
        
        $csv-&gt;combine( @fields ) or die;
        print $csv-&gt;string, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This module is inherited from Text::CSV::Encoded::Coder::Encode.</p> <h2>USE</h2>
<p>Except for 2 attributes, same as Text::CSV::Encoded::Coder::Encode.</p> <h3>encoding_in</h3>
<pre>    $csv = $csv-&gt;encoding_in( $encoding_list_ref );
</pre>
<p>The accessor to an encoding for pre-parsing CSV strings. If no encoding is given, returns current $encoding, otherwise the object itself.</p>

<pre>    $encoding_list_ref = $csv-&gt;encoding_in()
</pre>
<p>When you pass a list reference, it might guess the encoding from the given list.</p>

<pre>    $csv-&gt;encoding_in( ['shiftjis', 'euc-jp', 'iso-20022-jp'] );
</pre>
<p>If it cannot guess the encoding, the first encoding of the list is used.</p> <h3>encoding</h3>
<pre>    $csv = $csv-&gt;encoding( $encoding_list_ref );
    $encoding_list_ref = $csv-&gt;encoding();
</pre>
<p>You can pass a list reference to this attribute only:</p>

<pre>  * For list data consumed by combine().
  * For list reference returned by getline().
</pre>
<p>In other word, in &quot;combine&quot; and &quot;print&quot;, it might guess an encoding for the passing list data. If it cannot guess the encoding, the first encoding of the list is used.</p> <h2>SEE ALSO</h2>
<p>Encode, Encode::Guess</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2013 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
