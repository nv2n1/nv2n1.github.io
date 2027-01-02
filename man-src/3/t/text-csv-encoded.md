---
title: "Text::CSV::Encoded(3)"
name: "text-csv-encoded"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-csv-encoded/"
description: "Text::CSV::Encoded – Encoding aware Text::CSV."
---

<p>Text::CSV::Encoded – Encoding aware Text::CSV.</p> <h2>VERSION</h2>
<p>version 0.25</p> <h2>SYNOPSIS</h2>
<pre><code>    # Here in Perl 5.8 or later
    $csv = Text::CSV::Encoded-&gt;new ({
        encoding_in  =&gt; "iso-8859-1", # the encoding comes into   Perl
        encoding_out =&gt; "cp1252",     # the encoding comes out of Perl
    });
    # parsing CSV is regarded as input
    $csv-&gt;parse( $line );      # $line is a iso-8859-1 encoded string
    @columns = $csv-&gt;fields(); # they are unicode data
    # combining list is regarded as output
    $csv-&gt;combine(@columns);   # they are unicode data
    $line = $csv-&gt;string();    # $line is a cp1252 encoded string
    # if you want for returned @columns to be encoded in $encoding
    #   or want for combining @columns to be assumed in $encoding
    $csv-&gt;encoding( $encoding );
    # change input/output encodings
    $csv-&gt;encoding_in('shiftjis')-&gt;encoding_out('utf8');
    $csv-&gt;eol("\n");
    open (my $in,  "sjis.csv");
    open (my $out, "output.csv");
    # change an encoding from shiftjis to utf8
    while( my $columns = $csv-&gt;getline( $in ) ) {
        $csv-&gt;print( $out, $columns );
    }
    close($in);
    close($out);
    # simple shortcuts
    # (regardless of encoding_in/out and encoding)
    $uni_columns = $csv-&gt;decode( 'euc-jp', $line );         # euc-jp =&gt; unicode
    $line        = $csv-&gt;encode( 'euc-jp', $uni_columns );  # unicode =&gt; euc-jp
    # pass check value to coder class
    $csv-&gt;coder-&gt;encode_check_value( Encode::FB_PERLQQ );</code></pre><h2>DESCRIPTION</h2>
<p>This module inherits Text::CSV and is aware of input/output encodings.</p> <h2>ENCODINGS</h2>
<p>Acceptable names of encodings (&quot;encoding_in&quot;, &quot;encoding_out&quot; and &quot;encoding&quot;) are depend upon its coder class (see to &quot;CODER CLASS&quot;). But these names should be based on Encode supported names. See to Encode::Supported and Encode::Alias.</p> <h2>METHODS</h2> <h3>new</h3>
<pre>    $csv = Text::CSV::Encoded-&gt;new();
    Text::CSV::Encoded-&gt;error_diag unless $csv; # report error message
</pre>
<p>Creates a new Text::CSV::Encoded object. It can take all options of Text::CSV. Of course, &quot;binary&quot; option is always on.</p>
<p>If Text::CSV::Encoded fails in constructing, you can get an error message using &quot;error_diag&quot;. See to &quot;error_diag&quot; in Text::CSV.</p>
<p>The following options are supported by this method:</p>
<dl> 
<dt>encoding</dt> 
<dd>The encoding of list data in below cases.  <pre>  * list data returned by fields() after successful parse().
  * list data consumed by combine().
  * list reference returned by getline().
  * list reference taken by print().
    </pre> <p>See to &quot;encoding&quot;.</p> </dd> 
<dt>encoding_in</dt> 
 
<dt>encoding_io_in</dt> 
 
<dt>encoding_to_parse</dt> 
<dd>The encoding for pre-parsing CSV strings. See to &quot;encoding_in&quot;. <p>&quot;encoding_io_in&quot; is an alias to &quot;encoding_in&quot;. If both &quot;encoding_in&quot; and &quot;encoding_io_in&quot; are set at the same time, the &quot;encoding_in&quot; takes precedence.</p> <p>&quot;encoding_to_parse&quot; is an alias to &quot;encoding_in&quot;. If both &quot;encoding_in&quot; and &quot;encoding_to_parse&quot; are set at the same time, the &quot;encoding_in&quot; takes precedence.</p> </dd> 
<dt>encoding_out</dt> 
 
<dt>encoding_io_out</dt> 
 
<dt>encoding_to_combine</dt> 
<dd>The encoding for combined CSV strings. See to &quot;encoding_out&quot;. <p>&quot;encoding_io_out&quot; is an alias to &quot;encoding_out&quot;. If both &quot;encoding_out&quot; and &quot;encoding_io_out&quot; are set at the same time, the &quot;encoding_out&quot; takes precedence.</p> <p>&quot;encoding_to_combine&quot; is an alias to &quot;encoding_out&quot;. If both &quot;encoding_out&quot; and &quot;encoding_io_out&quot; are set at the same time, the &quot;encoding_out&quot; takes precedence.</p> </dd> 
<dt>coder_class</dt> 
<dd>A name of coder class that really decodes and encodes data.</dd>
</dl> <h3>encoding_in</h3>
<pre>    $csv = $csv-&gt;encoding_in( $encoding );
</pre>
<p>The accessor to an encoding for pre-parsing CSV strings. If no encoding is given, returns current $encoding, otherwise the object itself.</p>

<pre>    $encoding = $csv-&gt;encoding_in()
</pre>
<p>In &quot;parse&quot; or &quot;getline&quot;, the $csv will assume CSV data as the given encoding. If &quot;encoding_in&quot; is not specified or is set with false value (undef), it will assume input CSV strings as Unicode (not UTF-8) when Text::CSV::Encoded::Coder::Encode is used.</p>

<pre>    $csv-&gt;encoding_in( undef );
    # assume as Unicode when Text::CSV::Encoded::Coder::Encode is used.
</pre>
<p>If you pass a list reference that contains multiple encodings to the method, the working are depend upon the coder class. For example, if you use the coder class with Text::CSV::Encoded::Coder::EncodeGuess, it might guess the encoding from the given list.</p>

<pre>    $csv-&gt;coder_class( 'Text::CSV::Encoded::Coder::EncodeGuess' );
    $csv-&gt;encoding_in( ['shiftjis', 'euc-jp', 'iso-20022-jp'] );
</pre>
<p>See to &quot;Coder Class&quot; and Text::CSV::Encoded::Coder::EncodeGuess.</p> <h3>encoding_out</h3>
<pre>    $csv = $csv-&gt;encoding_out( $encoding );
</pre>
<p>The accessor to an encoding for converting combined CSV strings. If no encoding is given, returns current $encoding, otherwise the object itself.</p>

<pre>    $encoding = $csv-&gt;encoding_out();
</pre>
<p>In &quot;combine&quot; or &quot;print&quot;, the $csv will return a result string encoded in the given encoding. If &quot;encoding_out&quot; is not specified or is set with false value, it will return a result string as Unicode (not UTF-8).</p>

<pre>    $csv-&gt;encoding_out( undef );
    # return as Unicode when Text::CSV::Encoded::Coder::Encode is used.
</pre>
<p>You must not pass a list reference to &quot;encoding_out&quot;, unlike &quot;encoding_in&quot; or &quot;encoding&quot;.</p> <h3>encoding</h3>
<pre>    $csv = $csv-&gt;encoding( $encoding );
    $encoding = $csv-&gt;encoding();
</pre>
<p>The accessor to an encoding for list data in the below cases.</p>

<pre>  * list data returned by fields() after successful parse().
  * list data consumed by combine().
  * list reference returned by getline().
  * list reference taken by print().
</pre>
<p>In other word, in &quot;parse&quot; and &quot;getline&quot;, &quot;encoding&quot; is an encoding of the returned list. And in &quot;combine&quot; and &quot;print&quot;, it is assumed as an encoding for the passing list data.</p>
<p>If &quot;encoding&quot; is not specified or is set with false value (&quot;undef&quot;), the field data will be regarded as Unicode (when Text::CSV::Encoded::Coder::Encode is used).</p>

<pre>    # ex.) a source code is encoded in euc-jp, and print to stdout in shiftjis.
    @fields = ( .... );
    $csv-&gt;encoding('euc-jp')
        -&gt;encoding_to_combine('shiftjis') # same as encoding_out
        -&gt;combine( @fields ); # from euc-jp to shift_jis
    print $csv-&gt;string;
    $csv-&gt;encoding('shiftjis')
        -&gt;encoding_to_parse('shiftjis') # same as encoding_in
        -&gt;parse( $csv-&gt;string ); # from shift_jis to shift_jis
    print join(&quot;, &quot;, $csv-&gt;fields );
</pre>
<p>If you pass a list reference contains multiple encodings to the method, The working are depend upon the coder class. For example, Text::CSV::Encoded::EncodeGuess might guess the encoding from the given list.</p>

<pre>    $csv-&gt;coder_class( 'Text::CSV::Encoded::Coder::EncodeGuess' );
    $csv-&gt;encoding( ['ascii', 'ucs2'] )-&gt;combine( @cols );
</pre>
<p>See to &quot;Coder Class&quot; and Text::CSV::Encoded::Coder::EncodeGuess.</p> <h3>parse/combine/getline/print</h3>
<pre>    $csv-&gt;parse( $encoded_string );
    @unicode_array = $csv-&gt;fields();
    $csv-&gt;combine( @unicode_array );
    $encoded_string = $csv-&gt;string;
    $unicode_arrayref = $csv-&gt;getline( $io );
    # get arrayref contains unicode strings
    $csv-&gt;print( $io, $unicode_arrayref );
    # print $io with string encoded in $csv-&gt;encoded_in.
    $encoded_arrayref = $csv-&gt;getline( $io =&gt; $encoding )
    # directly encoded in $encoding.
</pre>
<p>Here is the relation of &quot;encoding_in&quot;, &quot;encoding_out&quot; and &quot;encoding&quot;.</p>

<pre>    # CSV string        =&gt;  (getline/parsed)  =&gt;     Perl array
    #           assumed as                  encoded in
    #                encoding_in                encoding
    # Perl array        =&gt;  (print/combined)  =&gt;     CSV string
    #           assumed as                  encoded in
    #               encoding                    encoding_out
</pre>
<p>If you want to treat Perl array data as Unicode in Perl5.8 and later, don't specify &quot;encoding&quot; (or set &quot;undef&quot; into &quot;encoding&quot;).</p> <h3>decode</h3>
<pre>    $arrayref = $csv-&gt;decode( $encoding, $encoded_string );
    $arrayref = $csv-&gt;decode( $string );
</pre>
<p>A short cut method to convert CSV to Perl. Without $encoding, $string is assumed as a Unicode.</p>
<p>The returned value status is depend upon its coder class. With Text::CSV::Encoded::Coder::Encode, $arrayref contains Unicode strings.</p> <h3>encode</h3>
<pre>    $encoded_string = $csv-&gt;encode( $encoding, $arrayref );
    $string = $csv-&gt;encode( $arrayref );
</pre>
<p>A short cut method to convert Perl to CSV. With Text::CSV::Encoded::Coder::Encode, $arrayref is assumed to contain Unicode strings.</p>
<p>Without $encoding, return as is.</p> <h3>coder_class</h3>
<pre>    $csv = $csv-&gt;coder_class( $classname );
    $classname = $csv-&gt;coder_class();
</pre>
<p>Returns the coder class name. See to &quot;CODER CLASS&quot;.</p> <h3>coder</h3>
<pre>    $coder = $csv-&gt;coder();
</pre>
<p>Returns a coder object.</p> <h3>automtic_UTF8</h3>
<p>In Text::CSV_XS version 0.99 and Text::CSV_PP version 1.30 or later, They return UNICODE stinrgs in case of parsing utf8 encoded text. Backend module has that feature, automatic_UTF8 returns true. (This method is for internal code.)</p> <h2>CODER CLASS</h2>
<p>Text::CSV::Encoded delegates the encoding converting process to another module. Since version 5.8, Perl standardly has Encode module. So the default coder module Text::CSV::Encoded::Coder::Encode also uses it. In this case, you don't have to take care of it.</p>
<p>In older Perl, the default is Text::CSV::Encoded::Coder::Base. It does nothing. So you have to make a coder module using your favorite converting module, for example, Unicode::String or Jcode and so on.</p>
<p>Please check Text::CSV::Encoded::Coder::Base and Text::CSV::Encoded::Coder::Encode to make such a module.</p>
<p>In calling Text::CSV::Encoded, you can set another coder module with &quot;coder_class&quot;;</p>

<pre>  use Text::CSV::Encoded coder_class =&gt; 'YourCoder';
</pre>
<p>This will call &quot;YourCoder&quot; module in runtime.</p> <h3>Use Encode module</h3>
<p>Perl 5.8 or later, Text::CSV::Encoded use Text::CSV::Encoded::Coder::Encode as its backend engine. You can set &quot;encoding_in&quot;, &quot;encoding_out&quot; and &quot;encoding&quot; with Encode supported encodings. See to Encode::Supported and Encode::Alias.</p>
<p>Without &quot;encoding&quot; (or set &quot;undef&quot;), &quot;parse&quot;/&quot;getline&quot;/&quot;getline_hr&quot; return list data whose entries are &quot;Unicode&quot; strings. On the contrary, &quot;combine&quot;/&quot;print&quot; take data as &quot;Unicode&quot; string list.</p>
<p>About the extra methods &quot;decode&quot; and &quot;encode&quot;. &quot;decode&quot; returns &quot;Unicode&quot; string list and &quot;encode&quot; takes &quot;Unicode&quot; string list. But If no $encoding is passed to &quot;encode&quot;, it returns a non-Unicode CSV string for non-Unicode list data.</p> <h3>Use Encode::Guess module</h3>
<p>If you don't know definitely input CSV data encoding (for parse/getline), Text::CSV::Encoded::Coder::EncodeGuess may be useful to you. It inherits from Text::CSV::Encoded::Coder::Encode, so you can treate methods and attributes as same as Text::CSV::Encoded::Coder::Encode. And it provides a guessing fucntion with Encode::Guess.</p>
<p>When it is backend coder class, &quot;encoding_in&quot; and &quot;encoding&quot; can take a encoding list reference, and then it might guess the encoding from the given list.</p>

<pre>    $csv-&gt;encoding_in( ['shiftjis', 'euc-jp'] )-&gt;parse( $sjis_or_eucjp_encoded_csv_string );
</pre>
<p>It is important to remember the guessing feature is not always successful.</p>
<p>Or, the method can be applied to &quot;encoding&quot;. For example, you want to convert data from Microsoft Excel to CSV.</p>

<pre>    use Text::CSV::Encoded  coder_class =&gt; 'Text::CSV::Encoded::Coder::EncodeGuess';
    use Spreadsheet::ParseExcel;
    my $csv = Text::CSV::Encoded-&gt;new( eol =&gt; &quot;\n&quot; );
    $csv-&gt;encoding( ['ucs2', 'ascii'] ); # guessing ucs2 or ascii?
    $csv-&gt;encoding_out('shiftjis'); # print in shift_jis
    my $excel = Spreadsheet::ParseExcel::Workbook-&gt;Parse( $file );
    my $sheet = $excel-&gt;{Worksheet}-&gt;[0];
    for my $row ( $sheet-&gt;{MinRow} .. $sheet-&gt;{MaxRow} ) {
        my @fields;
        for my $col ( $sheet-&gt;{MinCol} ..  $sheet-&gt;{MaxCol} ) {
            my $cell = $sheet-&gt;{Cells}[$row][$col];
            push @fields, $cell-&gt;{Val};
        }
        $csv-&gt;print( \@fields );
    }
</pre>
<p>In this case, guessing for list data. After combining, you may have a need to clear &quot;encoding&quot;. Again remember that the feature is not always successful.</p>
<p>In addtion, Microsoft Excel data converting is a carefult thing. See to &quot;CAVEATS&quot; in Text::CSV_XS.</p> <h3>Use XXX module</h3>
<p>Someone might make a new coder module in older version Perl... There is an example with Jcode in Text::CSV::Encoded::Coder::Base document.</p> <h2>TODO</h2>
<dl> 
<dt>More sophisticated tests - Welcome!</dt> 
 
<dt>Speed</dt> 

</dl> <h2>SEE ALSO</h2>
<p>Text::CSV, Text::CSV_XS, Encode, Encode::Guess, utf8, Text::CSV::Encoded::Coder::Base, Text::CSV::Encoded::Coder::Encode, Text::CSV::Encoded::Coder::EncodeGuess</p> <h2>AUTHOR</h2>
<p>Makamaka Hannyaharamitu, &lt;makamaka[at]cpan.org&gt;</p>
<p>The basic idea for this module and suggestions were given by H.Merijn Brand. He and Juerd advised me many points about documents and sources.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2008-2013 by Makamaka Hannyaharamitu</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
