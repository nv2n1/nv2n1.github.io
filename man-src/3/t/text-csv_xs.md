---
title: "Text::CSV_XS(3)"
name: "text-csv_xs"
section: "3"
letter: "t"
url: "/docs/linux/man/3-text-csv_xs/"
description: "Text::CSV_XS – comma-separated values manipulation routines"
---

<p>Text::CSV_XS – comma-separated values manipulation routines</p> <h2>SYNOPSIS</h2>
<pre><code> # Functional interface
 use Text::CSV_XS qw( csv );
 # Read whole file in memory
 my $aoa = csv (in =&gt; "data.csv");    # as array of array
 my $aoh = csv (in =&gt; "data.csv",
                headers =&gt; "auto");   # as array of hash
 # Write array of arrays as csv file
 csv (in =&gt; $aoa, out =&gt; "file.csv", sep_char =&gt; ";");
 # Only show lines where "code" is odd
 csv (in =&gt; "data.csv", filter =&gt; { code =&gt; sub { $_ % 2 }});
 # Object interface
 use Text::CSV_XS;
 my @rows;
 # Read/parse CSV
 my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 open my $fh, "&lt;:encoding(utf8)", "test.csv" or die "test.csv: $!";
 while (my $row = $csv-&gt;getline ($fh)) {
     $row-&gt;[2] =~ m/pattern/ or next; # 3rd field should match
     push @rows, $row;
     }
 close $fh;
 # and write as CSV
 open $fh, "&gt;:encoding(utf8)", "new.csv" or die "new.csv: $!";
 $csv-&gt;say ($fh, $_) for @rows;
 close $fh or die "new.csv: $!";</code></pre><h2>DESCRIPTION</h2>
<p>Text::CSV_XS provides facilities for the composition and decomposition of comma-separated values. An instance of the Text::CSV_XS class will combine fields into a &quot;CSV&quot; string and parse a &quot;CSV&quot; string into fields.</p>
<p>The module accepts either strings or files as input and support the use of user-specified characters for delimiters, separators, and escapes.</p> <h3>Embedded newlines</h3>
<p><b>Important Note</b>: The default behavior is to accept only ASCII characters in the range from 0x20 (space) to 0x7E (tilde). This means that the fields can not contain newlines. If your data contains newlines embedded in fields, or characters above 0x7E (tilde), or binary data, you <b><i>must</i></b><b></b> set &quot;binary =&gt; 1&quot; in the call to &quot;new&quot;. To cover the widest range of parsing options, you will always want to set binary.</p>
<p>But you still have the problem that you have to pass a correct line to the &quot;parse&quot; method, which is more complicated from the usual point of usage:</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, eol =&gt; $/ });
 while (&lt;&gt;) {           #  WRONG!
     $csv-&gt;parse ($_);
     my @fields = $csv-&gt;fields ();
     }
</pre>
<p>this will break, as the &quot;while&quot; might read broken lines: it does not care about the quoting. If you need to support embedded newlines, the way to go is to <b>not</b> pass &quot;eol&quot; in the parser (it accepts &quot;\n&quot;, &quot;\r&quot;, <b>and</b> &quot;\r\n&quot; by default) and then</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1 });
 open my $fh, &quot;&lt;&quot;, $file or die &quot;$file: $!&quot;;
 while (my $row = $csv-&gt;getline ($fh)) {
     my @fields = @$row;
     }
</pre>
<p>The old(er) way of using global file handles is still supported</p>

<pre> while (my $row = $csv-&gt;getline (*ARGV)) { ... }
</pre> <h3>Unicode</h3>
<p>Unicode is only tested to work with perl-5.8.2 and up.</p>
<p>See also &quot;BOM&quot;.</p>
<p>The simplest way to ensure the correct encoding is used for in- and output is by either setting layers on the filehandles, or setting the &quot;encoding&quot; argument for &quot;csv&quot;.</p>

<pre> open my $fh, &quot;&lt;:encoding(UTF-8)&quot;, &quot;in.csv&quot;  or die &quot;in.csv: $!&quot;;
or
 my $aoa = csv (in =&gt; &quot;in.csv&quot;,     encoding =&gt; &quot;UTF-8&quot;);
 open my $fh, &quot;&gt;:encoding(UTF-8)&quot;, &quot;out.csv&quot; or die &quot;out.csv: $!&quot;;
or
 csv (in =&gt; $aoa, out =&gt; &quot;out.csv&quot;, encoding =&gt; &quot;UTF-8&quot;);
</pre>
<p>On parsing (both for &quot;getline&quot; and &quot;parse&quot;), if the source is marked being UTF8, then all fields that are marked binary will also be marked UTF8.</p>
<p>On combining (&quot;print&quot; and &quot;combine&quot;): if any of the combining fields was marked UTF8, the resulting string will be marked as UTF8. Note however that all fields <i>before</i> the first field marked UTF8 and contained 8-bit characters that were not upgraded to UTF8, these will be &quot;bytes&quot; in the resulting string too, possibly causing unexpected errors. If you pass data of different encoding, or you don't know if there is different encoding, force it to be upgraded before you pass them on:</p>

<pre> $csv-&gt;print ($fh, [ map { utf8::upgrade (my $x = $_); $x } @data ]);
</pre>
<p>For complete control over encoding, please use Text::CSV::Encoded:</p>

<pre> use Text::CSV::Encoded;
 my $csv = Text::CSV::Encoded-&gt;new ({
     encoding_in  =&gt; &quot;iso-8859-1&quot;, # the encoding comes into   Perl
     encoding_out =&gt; &quot;cp1252&quot;,     # the encoding comes out of Perl
     });
 $csv = Text::CSV::Encoded-&gt;new ({ encoding  =&gt; &quot;utf8&quot; });
 # combine () and print () accept *literally* utf8 encoded data
 # parse () and getline () return *literally* utf8 encoded data
 $csv = Text::CSV::Encoded-&gt;new ({ encoding  =&gt; undef }); # default
 # combine () and print () accept UTF8 marked data
 # parse () and getline () return UTF8 marked data
</pre> <h3>BOM</h3>
<p>BOM (or Byte Order Mark) handling is available only inside the &quot;header&quot; method. This method supports the following encodings: &quot;utf-8&quot;, &quot;utf-1&quot;, &quot;utf-32be&quot;, &quot;utf-32le&quot;, &quot;utf-16be&quot;, &quot;utf-16le&quot;, &quot;utf-ebcdic&quot;, &quot;scsu&quot;, &quot;bocu-1&quot;, and &quot;gb-18030&quot;. See Wikipedia &lt;https://en.wikipedia.org/wiki/Byte_order_mark&gt;.</p>
<p>If a file has a BOM, the easiest way to deal with that is</p>

<pre> my $aoh = csv (in =&gt; $file, detect_bom =&gt; 1);
</pre>
<p>All records will be encoded based on the detected BOM.</p>
<p>This implies a call to the &quot;header&quot; method, which defaults to also set the &quot;column_names&quot;. So this is <b>not</b> the same as</p>

<pre> my $aoh = csv (in =&gt; $file, headers =&gt; &quot;auto&quot;);
</pre>
<p>which only reads the first record to set &quot;column_names&quot; but ignores any meaning of possible present BOM.</p> <h2>SPECIFICATION</h2>
<p>While no formal specification for CSV exists, RFC 4180 &lt;https://datatracker.ietf.org/doc/html/rfc4180&gt; (<i>1</i>) describes the common format and establishes &quot;text/csv&quot; as the MIME type registered with the IANA. RFC 7111 &lt;https://datatracker.ietf.org/doc/html/rfc7111&gt; (<i>2</i>) adds fragments to CSV.</p>
<p>Many informal documents exist that describe the &quot;CSV&quot; format. &quot;How To: The Comma Separated Value (CSV) File Format&quot; &lt;http://creativyst.com/Doc/Articles/CSV/CSV01.shtml&gt; (<i>3</i>) provides an overview of the &quot;CSV&quot; format in the most widely used applications and explains how it can best be used and supported.</p>

<pre> 1) https://datatracker.ietf.org/doc/html/rfc4180
 2) https://datatracker.ietf.org/doc/html/rfc7111
 3) http://creativyst.com/Doc/Articles/CSV/CSV01.shtml
</pre>
<p>The basic rules are as follows:</p>
<p><b>CSV</b> is a delimited data format that has fields/columns separated by the comma character and records/rows separated by newlines. Fields that contain a special character (comma, newline, or double quote), must be enclosed in double quotes. However, if a line contains a single entry that is the empty string, it may be enclosed in double quotes. If a field's value contains a double quote character it is escaped by placing another double quote character next to it. The &quot;CSV&quot; file format does not require a specific character encoding, byte order, or line terminator format.</p>
<ul> <li>Each record is a single line ended by a line feed (ASCII/&quot;LF&quot;=0x0A) or a carriage return and line feed pair (ASCII/&quot;CRLF&quot;=&quot;0x0D 0x0A&quot;), however, line-breaks may be embedded.</li> <li>Fields are separated by commas.</li> <li>Allowable characters within a &quot;CSV&quot; field include 0x09 (&quot;TAB&quot;) and the inclusive range of 0x20 (space) through 0x7E (tilde). In binary mode all characters are accepted, at least in quoted fields.</li> <li>A field within &quot;CSV&quot; must be surrounded by double-quotes to contain a separator character (comma).</li>
</ul>
<p>Though this is the most clear and restrictive definition, Text::CSV_XS is way more liberal than this, and allows extension:</p>
<ul> <li>Line termination by a single carriage return is accepted by default</li> <li>The separation-, quote-, and escape character(s) can be any ASCII character in the range from 0x20 (space) to 0x7E (tilde). Characters outside this range may or may not work as expected. Multibyte characters, like UTF &quot;U+060C&quot; (ARABIC COMMA), &quot;U+FF0C&quot; (FULLWIDTH COMMA), &quot;U+241B&quot; (SYMBOL FOR ESCAPE), &quot;U+2424&quot; (SYMBOL FOR NEWLINE), &quot;U+FF02&quot; (FULLWIDTH QUOTATION MARK), and &quot;U+201C&quot; (LEFT DOUBLE QUOTATION MARK) (to give some examples of what might look promising) work for newer versions of perl for &quot;sep_char&quot;, and &quot;quote_char&quot; but not for &quot;escape_char&quot;. <p>If you use perl-5.8.2 or higher these three attributes are utf8-decoded, to increase the likelihood of success. This way &quot;U+00FE&quot; will be allowed as a quote character.</p> </li> <li>A field in &quot;CSV&quot; must be surrounded by double-quotes to make an embedded double-quote, represented by a pair of consecutive double-quotes, valid. In binary mode you may additionally use the sequence &quot;&quot;0&quot; for representation of a NULL byte. Using 0x00 in binary mode is just as valid.</li> <li>Several violations of the above specification may be lifted by passing some options as attributes to the object constructor.</li>
</ul> <h2>METHODS</h2> <h3>version</h3>
<p>(Class method) Returns the current module version.</p> <h3>new</h3>
<p>(Class method) Returns a new instance of class Text::CSV_XS. The attributes are described by the (optional) hash ref &quot;\%attr&quot;.</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ attributes ... });
</pre>
<p>The following attributes are available:</p>
<p><i>eol</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ eol =&gt; $/ });
           $csv-&gt;eol (undef);
 my $eol = $csv-&gt;eol;
</pre>
<p>The end-of-line string to add to rows for &quot;print&quot; or the record separator for &quot;getline&quot;.</p>
<p>When not passed in a <b>parser</b> instance, the default behavior is to accept &quot;\n&quot;, &quot;\r&quot;, and &quot;\r\n&quot;, so it is probably safer to not specify &quot;eol&quot; at all. Passing &quot;undef&quot; or the empty string behave the same.</p>
<p>When not passed in a <b>generating</b> instance, records are not terminated at all, so it is probably wise to pass something you expect. A safe choice for &quot;eol&quot; on output is either $/ or &quot;\r\n&quot;.</p>
<p>Common values for &quot;eol&quot; are &quot;\012&quot; (&quot;\n&quot; or Line Feed), &quot;\015\012&quot; (&quot;\r\n&quot; or Carriage Return, Line Feed), and &quot;\015&quot; (&quot;\r&quot; or Carriage Return). The &quot;eol&quot; attribute cannot exceed 7 (ASCII) characters.</p>
<p>If both $/ and &quot;eol&quot; equal &quot;\015&quot;, parsing lines that end on only a Carriage Return without Line Feed, will be &quot;parse&quot;d correct.</p>
<p><i>eol_type</i></p>

<pre> my $eol = $csv-&gt;eol_type;
</pre>
<p>This read-only method returns the internal state of what is considered the valid EOL for parsing.</p>
<p><i>sep_char</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ sep_char =&gt; &quot;;&quot; });
         $csv-&gt;sep_char (&quot;;&quot;);
 my $c = $csv-&gt;sep_char;
</pre>
<p>The char used to separate fields, by default a comma. (&quot;,&quot;). Limited to a single-byte character, usually in the range from 0x20 (space) to 0x7E (tilde). When longer sequences are required, use &quot;sep&quot;.</p>
<p>The separation character can not be equal to the quote character or to the escape character.</p>
<p>See also &quot;CAVEATS&quot;</p>
<p><i>sep</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ sep =&gt; &quot;\N{FULLWIDTH COMMA}&quot; });
           $csv-&gt;sep (&quot;;&quot;);
 my $sep = $csv-&gt;sep;
</pre>
<p>The chars used to separate fields, by default undefined. Limited to 8 bytes.</p>
<p>When set, overrules &quot;sep_char&quot;. If its length is one byte it acts as an alias to &quot;sep_char&quot;.</p>
<p>See also &quot;CAVEATS&quot;</p>
<p><i>quote_char</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ quote_char =&gt; &quot;'&quot; });
         $csv-&gt;quote_char (undef);
 my $c = $csv-&gt;quote_char;
</pre>
<p>The character to quote fields containing blanks or binary data, by default the double quote character (&quot;&quot;&quot;). A value of undef suppresses quote chars (for simple cases only). Limited to a single-byte character, usually in the range from 0x20 (space) to 0x7E (tilde). When longer sequences are required, use &quot;quote&quot;.</p>
<p>&quot;quote_char&quot; can not be equal to &quot;sep_char&quot;.</p>
<p><i>quote</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ quote =&gt; &quot;\N{FULLWIDTH QUOTATION MARK}&quot; });
             $csv-&gt;quote (&quot;'&quot;);
 my $quote = $csv-&gt;quote;
</pre>
<p>The chars used to quote fields, by default undefined. Limited to 8 bytes.</p>
<p>When set, overrules &quot;quote_char&quot;. If its length is one byte it acts as an alias to &quot;quote_char&quot;.</p>
<p>This method does not support &quot;undef&quot;. Use &quot;quote_char&quot; to disable quotation.</p>
<p>See also &quot;CAVEATS&quot;</p>
<p><i>escape_char</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ escape_char =&gt; &quot;\\&quot; });
         $csv-&gt;escape_char (&quot;:&quot;);
 my $c = $csv-&gt;escape_char;
</pre>
<p>The character to escape certain characters inside quoted fields. This is limited to a single-byte character, usually in the range from 0x20 (space) to 0x7E (tilde).</p>
<p>The &quot;escape_char&quot; defaults to being the double-quote mark (&quot;&quot;&quot;). In other words the same as the default &quot;quote_char&quot;. This means that doubling the quote mark in a field escapes it:</p>

<pre> &quot;foo&quot;,&quot;bar&quot;,&quot;Escape &quot;&quot;quote mark&quot;&quot; with two &quot;&quot;quote marks&quot;&quot;&quot;,&quot;baz&quot;
</pre>
<p>If you change the &quot;quote_char&quot; without changing the &quot;escape_char&quot;, the &quot;escape_char&quot; will still be the double-quote (&quot;&quot;&quot;). If instead you want to escape the &quot;quote_char&quot; by doubling it you will need to also change the &quot;escape_char&quot; to be the same as what you have changed the &quot;quote_char&quot; to.</p>
<p>Setting &quot;escape_char&quot; to &quot;undef&quot; or &quot;&quot; will completely disable escapes and is greatly discouraged. This will also disable &quot;escape_null&quot;.</p>
<p>The escape character can not be equal to the separation character.</p>
<p><i>binary</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1 });
         $csv-&gt;binary (0);
 my $f = $csv-&gt;binary;
</pre>
<p>If this attribute is 1, you may use binary characters in quoted fields, including line feeds, carriage returns and &quot;NULL&quot; bytes. (The latter could be escaped as &quot;&quot;0&quot;.) By default this feature is off.</p>
<p>If a string is marked UTF8, &quot;binary&quot; will be turned on automatically when binary characters other than &quot;CR&quot; and &quot;NL&quot; are encountered. Note that a simple string like &quot;\x{00a0}&quot; might still be binary, but not marked UTF8, so setting &quot;{ binary =&gt; 1 }&quot; is still a wise option.</p>
<p><i>strict</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ strict =&gt; 1 });
         $csv-&gt;strict (0);
 my $f = $csv-&gt;strict;
</pre>
<p>If this attribute is set to 1, any row that parses to a different number of fields than the previous row will cause the parser to throw error 2014.</p>
<p>Empty rows or rows that result in no fields (like comment lines) are exempt from these checks.</p>
<p><i>strict_eol</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ strict_eol =&gt; 1 });
         $csv-&gt;strict_eol (0);
 my $f = $csv-&gt;strict_eol;
</pre>
<p>If this attribute is set to 0, no EOL consistency checks are done.</p>
<p>If this attribute is set to 1, any row that parses with a EOL other than the EOL from the first row will cause a warning. The error will be ignored and parsing continues. This warning is only thrown once. Note that in data with various different line endings, &quot;\r\r&quot; will still throw an error that cannot be ignored.</p>
<p>If this attribute is set to 2 or higher, any row that parses with a EOL other than the EOL from the first row will cause error 2016 to be thrown. The line being parsed to this error might not be stored in the result.</p>
<p><i>skip_empty_rows</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 1 });
         $csv-&gt;skip_empty_rows (&quot;eof&quot;);
 my $f = $csv-&gt;skip_empty_rows;
</pre>
<p>This attribute defines the behavior for empty rows: an &quot;eol&quot; immediately following the start of line. Default behavior is to return one single empty field.</p>
<p>This attribute is only used in parsing. This attribute is ineffective when using &quot;parse&quot; and &quot;fields&quot;.</p>
<p>Possible values for this attribute are</p>
<dl> 
<dt>0 | undef</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 0 });
 $csv-&gt;skip_empty_rows (undef);
    </pre> <p>No special action is taken. The result will be one single empty field.</p> </dd> 
<dt>1 | &quot;skip&quot;</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 1 });
 $csv-&gt;skip_empty_rows (&quot;skip&quot;);
    </pre> <p>The row will be skipped.</p> </dd> 
<dt>2 | &quot;eof&quot; | &quot;stop&quot;</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 2 });
 $csv-&gt;skip_empty_rows (&quot;eof&quot;);
    </pre> <p>The parsing will stop as if an &quot;eof&quot; was detected.</p> </dd> 
<dt>3 | &quot;die&quot;</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 3 });
 $csv-&gt;skip_empty_rows (&quot;die&quot;);
    </pre> <p>The parsing will stop. The internal error code will be set to 2015 and the parser will &quot;die&quot;.</p> </dd> 
<dt>4 | &quot;croak&quot;</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 4 });
 $csv-&gt;skip_empty_rows (&quot;croak&quot;);
    </pre> <p>The parsing will stop. The internal error code will be set to 2015 and the parser will &quot;croak&quot;.</p> </dd> 
<dt>5 | &quot;error&quot;</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; 5 });
 $csv-&gt;skip_empty_rows (&quot;error&quot;);
    </pre> <p>The parsing will fail. The internal error code will be set to 2015.</p> </dd> 
<dt>callback</dt> 
<dd> <pre> my $csv = Text::CSV_XS-&gt;new ({ skip_empty_rows =&gt; sub { [] } });
 $csv-&gt;skip_empty_rows (sub { [ 42, $., undef, &quot;empty&quot; ] });
    </pre> <p>The callback is invoked and its result used instead. If you want the parse to stop after the callback, make sure to return a false value.</p> <p>The returned value from the callback should be an array-ref. Any other type will cause the parse to stop, so these are equivalent in behavior:</p>  <pre> csv (in =&gt; $fh, skip_empty_rows =&gt; &quot;stop&quot;);
 csv (in =&gt; $fh. skip_empty_rows =&gt; sub { 0; });
    </pre> </dd>
</dl>
<p>Without arguments, the current value is returned: 0, 1, &quot;eof&quot;, &quot;die&quot;, &quot;croak&quot; or the callback.</p>
<p><i>formula_handling</i></p>
<p>Alias for &quot;formula&quot;</p>
<p><i>formula</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ formula =&gt; &quot;none&quot; });
         $csv-&gt;formula (&quot;none&quot;);
 my $f = $csv-&gt;formula;
</pre>
<p>This defines the behavior of fields containing <i>formulas</i>. As formulas are considered dangerous in spreadsheets, this attribute can define an optional action to be taken if a field starts with an equal sign (&quot;=&quot;).</p>
<p>For purpose of code-readability, this can also be written as</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ formula_handling =&gt; &quot;none&quot; });
         $csv-&gt;formula_handling (&quot;none&quot;);
 my $f = $csv-&gt;formula_handling;
</pre>
<p>Possible values for this attribute are</p>
<dl> 
<dt>none</dt> 
<dd>Take no specific action. This is the default.  <pre> $csv-&gt;formula (&quot;none&quot;);
    </pre> </dd> 
<dt>die</dt> 
<dd>Cause the process to &quot;die&quot; whenever a leading &quot;=&quot; is encountered.  <pre> $csv-&gt;formula (&quot;die&quot;);
    </pre> </dd> 
<dt>croak</dt> 
<dd>Cause the process to &quot;croak&quot; whenever a leading &quot;=&quot; is encountered. (See Carp)  <pre> $csv-&gt;formula (&quot;croak&quot;);
    </pre> </dd> 
<dt>diag</dt> 
<dd>Report position and content of the field whenever a leading &quot;=&quot; is found. The value of the field is unchanged.  <pre> $csv-&gt;formula (&quot;diag&quot;);
    </pre> </dd> 
<dt>empty</dt> 
<dd>Replace the content of fields that start with a &quot;=&quot; with the empty string.  <pre> $csv-&gt;formula (&quot;empty&quot;);
 $csv-&gt;formula (&quot;&quot;);
    </pre> </dd> 
<dt>undef</dt> 
<dd>Replace the content of fields that start with a &quot;=&quot; with &quot;undef&quot;.  <pre> $csv-&gt;formula (&quot;undef&quot;);
 $csv-&gt;formula (undef);
    </pre> </dd> 
<dt>a callback</dt> 
<dd>Modify the content of fields that start with a &quot;=&quot; with the return-value of the callback. The original content of the field is available inside the callback as $_;  <pre> # Replace all formula's with 42
 $csv-&gt;formula (sub { 42; });
 # same as $csv-&gt;formula (&quot;empty&quot;) but slower
 $csv-&gt;formula (sub { &quot;&quot; });
 # Allow =4+12
 $csv-&gt;formula (sub { s/^=(\d+\+\d+)$/$1/eer });
 # Allow more complex calculations
 $csv-&gt;formula (sub { eval { s{^=([-+*/0-9()]+)$}{$1}ee }; $_ });
    </pre> </dd>
</dl>
<p>All other values will give a warning and then fallback to &quot;diag&quot;.</p>
<p><i>decode_utf8</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ decode_utf8 =&gt; 1 });
         $csv-&gt;decode_utf8 (0);
 my $f = $csv-&gt;decode_utf8;
</pre>
<p>This attributes defaults to TRUE.</p>
<p>While <i>parsing</i>, fields that are valid UTF-8, are automatically set to be UTF-8, so that</p>

<pre>  $csv-&gt;parse (&quot;\xC4\xA8\n&quot;);
</pre>
<p>results in</p>

<pre>  PV(&quot;\304\250&quot;\0) [UTF8 &quot;\x{128}&quot;]
</pre>
<p>Sometimes it might not be a desired action. To prevent those upgrades, set this attribute to false, and the result will be</p>

<pre>  PV(&quot;\304\250&quot;\0)
</pre>
<p><i>auto_diag</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ auto_diag =&gt; 1 });
         $csv-&gt;auto_diag (2);
 my $l = $csv-&gt;auto_diag;
</pre>
<p>Set this attribute to a number between 1 and 9 causes &quot;error_diag&quot; to be automatically called in void context upon errors.</p>
<p>In case of error &quot;2012 - EOF&quot;, this call will be void.</p>
<p>If &quot;auto_diag&quot; is set to a numeric value greater than 1, it will &quot;die&quot; on errors instead of &quot;warn&quot;. If set to anything unrecognized, it will be silently ignored.</p>
<p>Future extensions to this feature will include more reliable auto-detection of &quot;autodie&quot; being active in the scope of which the error occurred which will increment the value of &quot;auto_diag&quot; with 1 the moment the error is detected.</p>
<p><i>diag_verbose</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ diag_verbose =&gt; 1 });
         $csv-&gt;diag_verbose (2);
 my $l = $csv-&gt;diag_verbose;
</pre>
<p>Set the verbosity of the output triggered by &quot;auto_diag&quot;. Currently only adds the current input-record-number (if known) to the diagnostic output with an indication of the position of the error.</p>
<p><i>blank_is_undef</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ blank_is_undef =&gt; 1 });
         $csv-&gt;blank_is_undef (0);
 my $f = $csv-&gt;blank_is_undef;
</pre>
<p>Under normal circumstances, &quot;CSV&quot; data makes no distinction between quoted- and unquoted empty fields. These both end up in an empty string field once read, thus</p>

<pre> 1,&quot;&quot;,,&quot; &quot;,2
</pre>
<p>is read as</p>

<pre> (&quot;1&quot;, &quot;&quot;, &quot;&quot;, &quot; &quot;, &quot;2&quot;)
</pre>
<p>When <i>writing</i> &quot;CSV&quot; files with either &quot;always_quote&quot; or &quot;quote_empty&quot; set, the unquoted <i>empty</i> field is the result of an undefined value. To enable this distinction when <i>reading</i> &quot;CSV&quot; data, the &quot;blank_is_undef&quot; attribute will cause unquoted empty fields to be set to &quot;undef&quot;, causing the above to be parsed as</p>

<pre> (&quot;1&quot;, &quot;&quot;, undef, &quot; &quot;, &quot;2&quot;)
</pre>
<p>Note that this is specifically important when loading &quot;CSV&quot; fields into a database that allows &quot;NULL&quot; values, as the perl equivalent for &quot;NULL&quot; is &quot;undef&quot; in DBI land.</p>
<p><i>empty_is_undef</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ empty_is_undef =&gt; 1 });
         $csv-&gt;empty_is_undef (0);
 my $f = $csv-&gt;empty_is_undef;
</pre>
<p>Going one step further than &quot;blank_is_undef&quot;, this attribute converts all empty fields to &quot;undef&quot;, so</p>

<pre> 1,&quot;&quot;,,&quot; &quot;,2
</pre>
<p>is read as</p>

<pre> (1, undef, undef, &quot; &quot;, 2)
</pre>
<p>Note that this affects only fields that are originally empty, not fields that are empty after stripping allowed whitespace. YMMV.</p>
<p><i>allow_whitespace</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ allow_whitespace =&gt; 1 });
         $csv-&gt;allow_whitespace (0);
 my $f = $csv-&gt;allow_whitespace;
</pre>
<p>When this option is set to true, the whitespace (&quot;TAB&quot;'s and &quot;SPACE&quot;'s) surrounding the separation character is removed when parsing. If either &quot;TAB&quot; or &quot;SPACE&quot; is one of the three characters &quot;sep_char&quot;, &quot;quote_char&quot;, or &quot;escape_char&quot; it will not be considered whitespace.</p>
<p>Now lines like:</p>

<pre> 1 , &quot;foo&quot; , bar , 3 , zapp
</pre>
<p>are parsed as valid &quot;CSV&quot;, even though it violates the &quot;CSV&quot; specs.</p>
<p>Note that <b>all</b> whitespace is stripped from both start and end of each field. That would make it <i>more</i> than a <i>feature</i> to enable parsing bad &quot;CSV&quot; lines, as</p>

<pre> 1,   2.0,  3,   ape  , monkey
</pre>
<p>will now be parsed as</p>

<pre> (&quot;1&quot;, &quot;2.0&quot;, &quot;3&quot;, &quot;ape&quot;, &quot;monkey&quot;)
</pre>
<p>even if the original line was perfectly acceptable &quot;CSV&quot;.</p>
<p><i>allow_loose_quotes</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ allow_loose_quotes =&gt; 1 });
         $csv-&gt;allow_loose_quotes (0);
 my $f = $csv-&gt;allow_loose_quotes;
</pre>
<p>By default, parsing unquoted fields containing &quot;quote_char&quot; characters like</p>

<pre> 1,foo &quot;bar&quot; baz,42
</pre>
<p>would result in parse error 2034. Though it is still bad practice to allow this format, we cannot help the fact that some vendors make their applications spit out lines styled this way.</p>
<p>If there is <b>really</b> bad &quot;CSV&quot; data, like</p>

<pre> 1,&quot;foo &quot;bar&quot; baz&quot;,42
</pre>
<p>or</p>

<pre> 1,&quot;&quot;foo bar baz&quot;&quot;,42
</pre>
<p>there is a way to get this data-line parsed and leave the quotes inside the quoted field as-is. This can be achieved by setting &quot;allow_loose_quotes&quot; <b>AND</b> making sure that the &quot;escape_char&quot; is <i>not</i> equal to &quot;quote_char&quot;.</p>
<p><i>allow_loose_escapes</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ allow_loose_escapes =&gt; 1 });
         $csv-&gt;allow_loose_escapes (0);
 my $f = $csv-&gt;allow_loose_escapes;
</pre>
<p>Parsing fields that have &quot;escape_char&quot; characters that escape characters that do not need to be escaped, like:</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ escape_char =&gt; &quot;\\&quot; });
 $csv-&gt;parse (qq{1,&quot;my bar\'s&quot;,baz,42});
</pre>
<p>would result in parse error 2025. Though it is bad practice to allow this format, this attribute enables you to treat all escape character sequences equal.</p>
<p><i>allow_unquoted_escape</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ allow_unquoted_escape =&gt; 1 });
         $csv-&gt;allow_unquoted_escape (0);
 my $f = $csv-&gt;allow_unquoted_escape;
</pre>
<p>A backward compatibility issue where &quot;escape_char&quot; differs from &quot;quote_char&quot; prevents &quot;escape_char&quot; to be in the first position of a field. If &quot;quote_char&quot; is equal to the default &quot;&quot;&quot; and &quot;escape_char&quot; is set to &quot;\&quot;, this would be illegal:</p>

<pre> 1,\0,2
</pre>
<p>Setting this attribute to 1 might help to overcome issues with backward compatibility and allow this style.</p>
<p><i>always_quote</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ always_quote =&gt; 1 });
         $csv-&gt;always_quote (0);
 my $f = $csv-&gt;always_quote;
</pre>
<p>By default the generated fields are quoted only if they <i>need</i> to be. For example, if they contain the separator character. If you set this attribute to 1 then <i>all</i> defined fields will be quoted. (&quot;undef&quot; fields are not quoted, see &quot;blank_is_undef&quot;). This makes it quite often easier to handle exported data in external applications. (Poor creatures who are better to use Text::CSV_XS. :)</p>
<p><i>quote_space</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ quote_space =&gt; 1 });
         $csv-&gt;quote_space (0);
 my $f = $csv-&gt;quote_space;
</pre>
<p>By default, a space in a field would trigger quotation. As no rule exists this to be forced in &quot;CSV&quot;, nor any for the opposite, the default is true for safety. You can exclude the space from this trigger by setting this attribute to 0.</p>
<p><i>quote_empty</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ quote_empty =&gt; 1 });
         $csv-&gt;quote_empty (0);
 my $f = $csv-&gt;quote_empty;
</pre>
<p>By default the generated fields are quoted only if they <i>need</i> to be. An empty (defined) field does not need quotation. If you set this attribute to 1 then <i>empty</i> defined fields will be quoted. (&quot;undef&quot; fields are not quoted, see &quot;blank_is_undef&quot;). See also &quot;always_quote&quot;.</p>
<p><i>quote_binary</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ quote_binary =&gt; 1 });
         $csv-&gt;quote_binary (0);
 my $f = $csv-&gt;quote_binary;
</pre>
<p>By default, all &quot;unsafe&quot; bytes inside a string cause the combined field to be quoted. By setting this attribute to 0, you can disable that trigger for bytes &quot;&gt;= 0x7F&quot;.</p>
<p><i>escape_null</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ escape_null =&gt; 1 });
         $csv-&gt;escape_null (0);
 my $f = $csv-&gt;escape_null;
</pre>
<p>By default, a &quot;NULL&quot; byte in a field would be escaped. This option enables you to treat the &quot;NULL&quot; byte as a simple binary character in binary mode (the &quot;{ binary =&gt; 1 }&quot; is set). The default is true. You can prevent &quot;NULL&quot; escapes by setting this attribute to 0.</p>
<p>When the &quot;escape_char&quot; attribute is set to undefined, this attribute will be set to false.</p>
<p>The default setting will encode &quot;=\x00=&quot; as</p>

<pre> &quot;=&quot;0=&quot;
</pre>
<p>With &quot;escape_null&quot; set, this will result in</p>

<pre> &quot;=\x00=&quot;
</pre>
<p>The default when using the &quot;csv&quot; function is &quot;false&quot;.</p>
<p>For backward compatibility reasons, the deprecated old name &quot;quote_null&quot; is still recognized.</p>
<p><i>keep_meta_info</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ keep_meta_info =&gt; 1 });
         $csv-&gt;keep_meta_info (0);
 my $f = $csv-&gt;keep_meta_info;
</pre>
<p>By default, the parsing of input records is as simple and fast as possible. However, some parsing information - like quotation of the original field - is lost in that process. Setting this flag to true enables retrieving that information after parsing with the methods &quot;meta_info&quot;, &quot;is_quoted&quot;, and &quot;is_binary&quot; described below. Default is false for performance.</p>
<p>If you set this attribute to a value greater than 9, then you can control output quotation style like it was used in the input of the the last parsed record (unless quotation was added because of other reasons).</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({
    binary         =&gt; 1,
    keep_meta_info =&gt; 1,
    quote_space    =&gt; 0,
    });
 my $row = $csv-&gt;parse (q{1,,&quot;&quot;, ,&quot; &quot;,f,&quot;g&quot;,&quot;h&quot;&quot;h&quot;,help,&quot;help&quot;});
 $csv-&gt;print (*STDOUT, \@row);
 # 1,,, , ,f,g,&quot;h&quot;&quot;h&quot;,help,help
 $csv-&gt;keep_meta_info (11);
 $csv-&gt;print (*STDOUT, \@row);
 # 1,,&quot;&quot;, ,&quot; &quot;,f,&quot;g&quot;,&quot;h&quot;&quot;h&quot;,help,&quot;help&quot;
</pre>
<p><i>undef_str</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ undef_str =&gt; &quot;\\N&quot; });
         $csv-&gt;undef_str (undef);
 my $s = $csv-&gt;undef_str;
</pre>
<p>This attribute optionally defines the output of undefined fields. The value passed is not changed at all, so if it needs quotation, the quotation needs to be included in the value of the attribute. Use with caution, as passing a value like &quot;,&quot;,,,,&quot;&quot;&quot; will for sure mess up your output. The default for this attribute is &quot;undef&quot;, meaning no special treatment.</p>
<p>This attribute is useful when exporting CSV data to be imported in custom loaders, like for MySQL, that recognize special sequences for &quot;NULL&quot; data.</p>
<p>This attribute has no meaning when parsing CSV data.</p>
<p><i>comment_str</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ comment_str =&gt; &quot;#&quot; });
         $csv-&gt;comment_str (undef);
 my $s = $csv-&gt;comment_str;
</pre>
<p>This attribute optionally defines a string to be recognized as comment. If this attribute is defined, all lines starting with this sequence will not be parsed as CSV but skipped as comment.</p>
<p>This attribute has no meaning when generating CSV.</p>
<p>Comment strings that start with any of the special characters/sequences are not supported (so it cannot start with any of &quot;sep_char&quot;, &quot;quote_char&quot;, &quot;escape_char&quot;, &quot;sep&quot;, &quot;quote&quot;, or &quot;eol&quot;).</p>
<p>For convenience, &quot;comment&quot; is an alias for &quot;comment_str&quot;.</p>
<p><i>verbatim</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ verbatim =&gt; 1 });
         $csv-&gt;verbatim (0);
 my $f = $csv-&gt;verbatim;
</pre>
<p>This is a quite controversial attribute to set, but makes some hard things possible.</p>
<p>The rationale behind this attribute is to tell the parser that the normally special characters newline (&quot;NL&quot;) and Carriage Return (&quot;CR&quot;) will not be special when this flag is set, and be dealt with as being ordinary binary characters. This will ease working with data with embedded newlines.</p>
<p>When &quot;verbatim&quot; is used with &quot;getline&quot;, &quot;getline&quot; auto-&quot;chomp&quot;'s every line.</p>
<p>Imagine a file format like</p>

<pre> M^^Hans^Janssen^Klas 2\n2A^Ja^11-06-2007#\r\n
</pre>
<p>where, the line ending is a very specific &quot;#\r\n&quot;, and the sep_char is a &quot;^&quot; (caret). None of the fields is quoted, but embedded binary data is likely to be present. With the specific line ending, this should not be too hard to detect.</p>
<p>By default, Text::CSV_XS' parse function is instructed to only know about &quot;\n&quot; and &quot;\r&quot; to be legal line endings, and so has to deal with the embedded newline as a real &quot;end-of-line&quot;, so it can scan the next line if binary is true, and the newline is inside a quoted field. With this option, we tell &quot;parse&quot; to parse the line as if &quot;\n&quot; is just nothing more than a binary character.</p>
<p>For &quot;parse&quot; this means that the parser has no more idea about line ending and &quot;getline&quot; &quot;chomp&quot;s line endings on reading.</p>
<p><i>types</i></p>
<p>A set of column types; the attribute is immediately passed to the &quot;types&quot; method.</p>
<p><i>callbacks</i></p>
<p>See the &quot;Callbacks&quot; section below.</p>
<p><i>accessors</i></p>
<p>To sum it up,</p>

<pre> $csv = Text::CSV_XS-&gt;new ();
</pre>
<p>is equivalent to</p>

<pre> $csv = Text::CSV_XS-&gt;new ({
     eol                   =&gt; undef, # \r, \n, or \r\n
     sep_char              =&gt; ',',
     sep                   =&gt; undef,
     quote_char            =&gt; '&quot;',
     quote                 =&gt; undef,
     escape_char           =&gt; '&quot;',
     binary                =&gt; 0,
     decode_utf8           =&gt; 1,
     auto_diag             =&gt; 0,
     diag_verbose          =&gt; 0,
     blank_is_undef        =&gt; 0,
     empty_is_undef        =&gt; 0,
     allow_whitespace      =&gt; 0,
     allow_loose_quotes    =&gt; 0,
     allow_loose_escapes   =&gt; 0,
     allow_unquoted_escape =&gt; 0,
     always_quote          =&gt; 0,
     quote_empty           =&gt; 0,
     quote_space           =&gt; 1,
     escape_null           =&gt; 1,
     quote_binary          =&gt; 1,
     keep_meta_info        =&gt; 0,
     strict                =&gt; 0,
     skip_empty_rows       =&gt; 0,
     formula               =&gt; 0,
     verbatim              =&gt; 0,
     undef_str             =&gt; undef,
     comment_str           =&gt; undef,
     types                 =&gt; undef,
     callbacks             =&gt; undef,
     });
</pre>
<p>For all of the above mentioned flags, an accessor method is available where you can inquire the current value, or change the value</p>

<pre> my $quote = $csv-&gt;quote_char;
 $csv-&gt;binary (1);
</pre>
<p>It is not wise to change these settings halfway through writing &quot;CSV&quot; data to a stream. If however you want to create a new stream using the available &quot;CSV&quot; object, there is no harm in changing them.</p>
<p>If the &quot;new&quot; constructor call fails, it returns &quot;undef&quot;, and makes the fail reason available through the &quot;error_diag&quot; method.</p>

<pre> $csv = Text::CSV_XS-&gt;new ({ ecs_char =&gt; 1 }) or
     die &quot;&quot;.Text::CSV_XS-&gt;error_diag ();
</pre>
<p>&quot;error_diag&quot; will return a string like</p>

<pre> &quot;INI - Unknown attribute 'ecs_char'&quot;
</pre> <h3>known_attributes</h3>
<pre> @attr = Text::CSV_XS-&gt;known_attributes;
 @attr = Text::CSV_XS::known_attributes;
 @attr = $csv-&gt;known_attributes;
</pre>
<p>This method will return an ordered list of all the supported attributes as described above. This can be useful for knowing what attributes are valid in classes that use or extend Text::CSV_XS.</p> <h3>print</h3>
<pre> $status = $csv-&gt;print ($fh, $colref);
</pre>
<p>Similar to &quot;combine&quot; + &quot;string&quot; + &quot;print&quot;, but much more efficient. It expects an array ref as input (not an array!) and the resulting string is not really created, but immediately written to the $fh object, typically an IO handle or any other object that offers a &quot;print&quot; method.</p>
<p>For performance reasons &quot;print&quot; does not create a result string, so all &quot;string&quot;, &quot;status&quot;, &quot;fields&quot;, and &quot;error_input&quot; methods will return undefined information after executing this method.</p>
<p>If $colref is &quot;undef&quot; (explicit, not through a variable argument) and &quot;bind_columns&quot; was used to specify fields to be printed, it is possible to make performance improvements, as otherwise data would have to be copied as arguments to the method call:</p>

<pre> $csv-&gt;bind_columns (\($foo, $bar));
 $status = $csv-&gt;print ($fh, undef);
</pre>
<p>A short benchmark</p>

<pre> my @data = (&quot;aa&quot; .. &quot;zz&quot;);
 $csv-&gt;bind_columns (\(@data));
 $csv-&gt;print ($fh, [ @data ]);   # 11800 recs/sec
 $csv-&gt;print ($fh,  \@data  );   # 57600 recs/sec
 $csv-&gt;print ($fh,   undef  );   # 48500 recs/sec
</pre> <h3>say</h3>
<pre> $status = $csv-&gt;say ($fh, $colref);
</pre>
<p>Like &quot;print&quot;, but &quot;eol&quot; defaults to &quot;$\&quot;.</p> <h3>print_hr</h3>
<pre> $csv-&gt;print_hr ($fh, $ref);
</pre>
<p>Provides an easy way to print a $ref (as fetched with &quot;getline_hr&quot;) provided the column names are set with &quot;column_names&quot;.</p>
<p>It is just a wrapper method with basic parameter checks over</p>

<pre> $csv-&gt;print ($fh, [ map { $ref-&gt;{$_} } $csv-&gt;column_names ]);
</pre> <h3>combine</h3>
<pre> $status = $csv-&gt;combine (@fields);
</pre>
<p>This method constructs a &quot;CSV&quot; record from @fields, returning success or failure. Failure can result from lack of arguments or an argument that contains an invalid character. Upon success, &quot;string&quot; can be called to retrieve the resultant &quot;CSV&quot; string. Upon failure, the value returned by &quot;string&quot; is undefined and &quot;error_input&quot; could be called to retrieve the invalid argument.</p> <h3>string</h3>
<pre> $line = $csv-&gt;string ();
</pre>
<p>This method returns the input to &quot;parse&quot; or the resultant &quot;CSV&quot; string of &quot;combine&quot;, whichever was called more recently.</p> <h3>getline</h3>
<pre> $colref = $csv-&gt;getline ($fh);
</pre>
<p>This is the counterpart to &quot;print&quot;, as &quot;parse&quot; is the counterpart to &quot;combine&quot;: it parses a row from the $fh handle using the &quot;getline&quot; method associated with $fh and parses this row into an array ref. This array ref is returned by the function or &quot;undef&quot; for failure. When $fh does not support &quot;getline&quot;, you are likely to hit errors.</p>
<p>When fields are bound with &quot;bind_columns&quot; the return value is a reference to an empty list.</p>
<p>The &quot;string&quot;, &quot;fields&quot;, and &quot;status&quot; methods are meaningless again.</p> <h3>getline_all</h3>
<pre> $arrayref = $csv-&gt;getline_all ($fh);
 $arrayref = $csv-&gt;getline_all ($fh, $offset);
 $arrayref = $csv-&gt;getline_all ($fh, $offset, $length);
</pre>
<p>This will return a reference to a list of getline ($fh) results. In this call, &quot;keep_meta_info&quot; is disabled. If $offset is negative, as with &quot;splice&quot;, only the last &quot;abs ($offset)&quot; records of $fh are taken into consideration. Parameters $offset and $length are expected to be integers. Non-integer values are interpreted as integer without check.</p>
<p>Given a CSV file with 10 lines:</p>

<pre> lines call
 ----- ---------------------------------------------------------
 0..9  $csv-&gt;getline_all ($fh)         # all
 0..9  $csv-&gt;getline_all ($fh,  0)     # all
 8..9  $csv-&gt;getline_all ($fh,  8)     # start at 8
 -     $csv-&gt;getline_all ($fh,  0,  0) # start at 0 first 0 rows
 0..4  $csv-&gt;getline_all ($fh,  0,  5) # start at 0 first 5 rows
 4..5  $csv-&gt;getline_all ($fh,  4,  2) # start at 4 first 2 rows
 8..9  $csv-&gt;getline_all ($fh, -2)     # last 2 rows
 6..7  $csv-&gt;getline_all ($fh, -4,  2) # first 2 of last  4 rows
</pre> <h3>getline_hr</h3>
<p>The &quot;getline_hr&quot; and &quot;column_names&quot; methods work together to allow you to have rows returned as hashrefs. You must call &quot;column_names&quot; first to declare your column names.</p>

<pre> $csv-&gt;column_names (qw( code name price description ));
 $hr = $csv-&gt;getline_hr ($fh);
 print &quot;Price for $hr-&gt;{name} is $hr-&gt;{price} EUR\n&quot;;
</pre>
<p>&quot;getline_hr&quot; will croak if called before &quot;column_names&quot;.</p>
<p>Note that &quot;getline_hr&quot; creates a hashref for every row and will be much slower than the combined use of &quot;bind_columns&quot; and &quot;getline&quot; but still offering the same easy to use hashref inside the loop:</p>

<pre> my @cols = @{$csv-&gt;getline ($fh)};
 $csv-&gt;column_names (@cols);
 while (my $row = $csv-&gt;getline_hr ($fh)) {
     print $row-&gt;{price};
     }
</pre>
<p>Could easily be rewritten to the much faster:</p>

<pre> my @cols = @{$csv-&gt;getline ($fh)};
 my $row = {};
 $csv-&gt;bind_columns (\@{$row}{@cols});
 while ($csv-&gt;getline ($fh)) {
     print $row-&gt;{price};
     }
</pre>
<p>Your mileage may vary for the size of the data and the number of rows. With perl-5.14.2 the comparison for a 100_000 line file with 14 columns:</p>

<pre>            Rate hashrefs getlines
 hashrefs 1.00/s       --     -76%
 getlines 4.15/s     313%       --
</pre> <h3>getline_hr_all</h3>
<pre> $arrayref = $csv-&gt;getline_hr_all ($fh);
 $arrayref = $csv-&gt;getline_hr_all ($fh, $offset);
 $arrayref = $csv-&gt;getline_hr_all ($fh, $offset, $length);
</pre>
<p>This will return a reference to a list of getline_hr ($fh) results. In this call, &quot;keep_meta_info&quot; is disabled.</p> <h3>parse</h3>
<pre> $status = $csv-&gt;parse ($line);
</pre>
<p>This method decomposes a &quot;CSV&quot; string into fields, returning success or failure. Failure can result from a lack of argument or the given &quot;CSV&quot; string is improperly formatted. Upon success, &quot;fields&quot; can be called to retrieve the decomposed fields. Upon failure calling &quot;fields&quot; will return undefined data and &quot;error_input&quot; can be called to retrieve the invalid argument.</p>
<p>You may use the &quot;types&quot; method for setting column types. See &quot;types&quot;' description below.</p>
<p>The $line argument is supposed to be a simple scalar. Everything else is supposed to croak and set error 1500.</p> <h3>fragment</h3>
<p>This function tries to implement RFC7111 (URI Fragment Identifiers for the text/csv Media Type) - https://datatracker.ietf.org/doc/html/rfc7111</p>

<pre> my $AoA = $csv-&gt;fragment ($fh, $spec);
</pre>
<p>In specifications, &quot;*&quot; is used to specify the <i>last</i> item, a dash (&quot;-&quot;) to indicate a range. All indices are 1-based: the first row or column has index 1. Selections can be combined with the semi-colon (&quot;;&quot;).</p>
<p>When using this method in combination with &quot;column_names&quot;, the returned reference will point to a list of hashes instead of a list of lists. A disjointed cell-based combined selection might return rows with different number of columns making the use of hashes unpredictable.</p>

<pre> $csv-&gt;column_names (&quot;Name&quot;, &quot;Age&quot;);
 my $AoH = $csv-&gt;fragment ($fh, &quot;col=3;8&quot;);
</pre>
<p>If the &quot;after_parse&quot; callback is active, it is also called on every line parsed and skipped before the fragment.</p>
<dl> 
<dt>row</dt> 
<dd> <pre> row=4
 row=5-7
 row=6-*
 row=1-2;4;6-*
    </pre> </dd> 
<dt>col</dt> 
<dd> <pre> col=2
 col=1-3
 col=4-*
 col=1-2;4;7-*
    </pre> </dd> 
<dt>cell</dt> 
<dd>In cell-based selection, the comma (&quot;,&quot;) is used to pair row and column  <pre> cell=4,1
    </pre> <p>The range operator (&quot;-&quot;) using &quot;cell&quot;s can be used to define top-left and bottom-right &quot;cell&quot; location</p>  <pre> cell=3,1-4,6
    </pre> <p>The &quot;*&quot; is only allowed in the second part of a pair</p>  <pre> cell=3,2-*,2    # row 3 till end, only column 2
 cell=3,2-3,*    # column 2 till end, only row 3
 cell=3,2-*,*    # strip row 1 and 2, and column 1
    </pre> <p>Cells and cell ranges may be combined with &quot;;&quot;, possibly resulting in rows with different numbers of columns</p>  <pre> cell=1,1-2,2;3,3-4,4;1,4;4,1
    </pre> <p>Disjointed selections will only return selected cells. The cells that are not specified will not be included in the returned set, not even as &quot;undef&quot;. As an example given a &quot;CSV&quot; like</p>  <pre> 11,12,13,...19
 21,22,...28,29
 :            :
 91,...97,98,99
    </pre> <p>with &quot;cell=1,1-2,2;3,3-4,4;1,4;4,1&quot; will return:</p>  <pre> 11,12,14
 21,22
 33,34
 41,43,44
    </pre> <p>Overlapping cell-specs will return those cells only once, So &quot;cell=1,1-3,3;2,2-4,4;2,3;4,2&quot; will return:</p>  <pre> 11,12,13
 21,22,23,24
 31,32,33,34
 42,43,44
    </pre> </dd>
</dl>
<p>RFC7111 &lt;https://datatracker.ietf.org/doc/html/rfc7111&gt; does <b>not</b> allow different types of specs to be combined (either &quot;row&quot; <i>or</i> &quot;col&quot; <i>or</i> &quot;cell&quot;). Passing an invalid fragment specification will croak and set error 2013.</p> <h3>column_names</h3>
<p>Set the &quot;keys&quot; that will be used in the &quot;getline_hr&quot; calls. If no keys (column names) are passed, it will return the current setting as a list.</p>
<p>&quot;column_names&quot; accepts a list of scalars (the column names) or a single array_ref, so you can pass the return value from &quot;getline&quot; too:</p>

<pre> $csv-&gt;column_names ($csv-&gt;getline ($fh));
</pre>
<p>&quot;column_names&quot; does <b>no</b> checking on duplicates at all, which might lead to unexpected results. Undefined entries will be replaced with the string &quot;\cAUNDEF\cA&quot;, so</p>

<pre> $csv-&gt;column_names (undef, &quot;&quot;, &quot;name&quot;, &quot;name&quot;);
 $hr = $csv-&gt;getline_hr ($fh);
</pre>
<p>will set &quot;$hr-&gt;{&quot;\cAUNDEF\cA&quot;}&quot; to the 1st field, &quot;$hr-&gt;{&quot;&quot;}&quot; to the 2nd field, and &quot;$hr-&gt;{name}&quot; to the 4th field, discarding the 3rd field.</p>
<p>&quot;column_names&quot; croaks on invalid arguments.</p> <h3>header</h3>
<p>Parse the CSV header and set &quot;sep&quot;, column_names and encoding.</p>

<pre> my @hdr = $csv-&gt;header ($fh);
 $csv-&gt;header ($fh, { sep_set =&gt; [ &quot;;&quot;, &quot;,&quot;, &quot;|&quot;, &quot;\t&quot; ] });
 $csv-&gt;header ($fh, { detect_bom =&gt; 1, munge_column_names =&gt; &quot;lc&quot; });
</pre>
<p>The first argument should be a file handle.</p>
<p>This method resets some object properties, as it is supposed to be invoked only once per file or stream. It will leave attributes &quot;column_names&quot; and &quot;bound_columns&quot; alone if setting column names is disabled. Reading headers on previously process objects might fail on perl-5.8.0 and older.</p>
<p>Assuming that the file opened for parsing has a header, and the header does not contain problematic characters like embedded newlines, read the first line from the open handle then auto-detect whether the header separates the column names with a character from the allowed separator list.</p>
<p>If any of the allowed separators matches, and none of the <i>other</i> allowed separators match, set &quot;sep&quot; to that separator for the current CSV_XS instance and use it to parse the first line, map those to lowercase, and use that to set the instance &quot;column_names&quot;:</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 open my $fh, &quot;&lt;&quot;, &quot;file.csv&quot;;
 binmode $fh; # for Windows
 $csv-&gt;header ($fh);
 while (my $row = $csv-&gt;getline_hr ($fh)) {
     ...
     }
</pre>
<p>If the header is empty, contains more than one unique separator out of the allowed set, contains empty fields, or contains identical fields (after folding), it will croak with error 1010, 1011, 1012, or 1013 respectively.</p>
<p>If the header contains embedded newlines or is not valid CSV in any other way, this method will croak and leave the parse error untouched.</p>
<p>A successful call to &quot;header&quot; will always set the &quot;sep&quot; of the $csv object. This behavior can not be disabled.</p>
<p><i>return value</i></p>
<p>On error this method will croak.</p>
<p>In list context, the headers will be returned whether they are used to set &quot;column_names&quot; or not.</p>
<p>In scalar context, the instance itself is returned. <b>Note</b>: the values as found in the header will effectively be <b>lost</b> if &quot;set_column_names&quot; is false.</p>
<p><i>Options</i></p>
<dl> 
<dt>sep_set</dt> 
<dd> <pre> $csv-&gt;header ($fh, { sep_set =&gt; [ &quot;;&quot;, &quot;,&quot;, &quot;|&quot;, &quot;\t&quot; ] });
    </pre> <p>The list of legal separators defaults to &quot;[ &quot;;&quot;, &quot;,&quot; ]&quot; and can be changed by this option. As this is probably the most often used option, it can be passed on its own as an unnamed argument:</p>  <pre> $csv-&gt;header ($fh, [ &quot;;&quot;, &quot;,&quot;, &quot;|&quot;, &quot;\t&quot;, &quot;::&quot;, &quot;\x{2063}&quot; ]);
    </pre> <p>Multi-byte sequences are allowed, both multi-character and Unicode. See &quot;sep&quot;.</p> </dd> 
<dt>detect_bom</dt> 
<dd> <pre> $csv-&gt;header ($fh, { detect_bom =&gt; 1 });
    </pre> <p>The default behavior is to detect if the header line starts with a BOM. If the header has a BOM, use that to set the encoding of $fh. This default behavior can be disabled by passing a false value to &quot;detect_bom&quot;.</p> <p>Supported encodings from BOM are: UTF-8, UTF-16BE, UTF-16LE, UTF-32BE, and UTF-32LE. BOM also supports UTF-1, UTF-EBCDIC, SCSU, BOCU-1, and GB-18030 but Encode does not (yet). UTF-7 is not supported.</p> <p>If a supported BOM was detected as start of the stream, it is stored in the object attribute &quot;ENCODING&quot;.</p>  <pre> my $enc = $csv-&gt;{ENCODING};
    </pre> <p>The encoding is used with &quot;binmode&quot; on $fh.</p> <p>If the handle was opened in a (correct) encoding, this method will <b>not</b> alter the encoding, as it checks the leading <b>bytes</b> of the first line. In case the stream starts with a decoded BOM (&quot;U+FEFF&quot;), &quot;{ENCODING}&quot; will be &quot;&quot; (empty) instead of the default &quot;undef&quot;.</p> </dd> 
<dt>munge_column_names</dt> 
<dd>This option offers the means to modify the column names into something that is most useful to the application. The default is to map all column names to lower case.  <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; &quot;lc&quot; });
    </pre> <p>The following values are available:</p>  <pre>  lc     - lower case
  uc     - upper case
  db     - valid DB field names
  none   - do not change
  \%hash - supply a mapping
  \&amp;cb   - supply a callback
    </pre> </dd>
</dl> <dl> 
<dt>Lower case</dt> 
<dd> <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; &quot;lc&quot; });
    </pre> <p>The header is changed to all lower-case</p>  <pre> $_ = lc;
    </pre> </dd> 
<dt>Upper case</dt> 
<dd> <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; &quot;uc&quot; });
    </pre> <p>The header is changed to all upper-case</p>  <pre> $_ = uc;
    </pre> </dd> 
<dt>Literal</dt> 
<dd> <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; &quot;none&quot; });
    </pre> </dd> 
<dt>Hash</dt> 
<dd> <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; { foo =&gt; &quot;sombrero&quot; });
    </pre> <p>if a value does not exist, the original value is used unchanged</p> </dd> 
<dt>Database</dt> 
<dd> <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; &quot;db&quot; });
    </pre> </dd>
</dl> <ul> <li>lower-case</li> <li>all sequences of non-word characters are replaced with an underscore</li> <li>all leading underscores are removed</li>
</ul> 
<pre> $_ = lc (s/\W+/_/gr =~ s/^_+//r);
</pre> <dl> 
<dt>Callback</dt> 
<dd> <pre> $csv-&gt;header ($fh, { munge_column_names =&gt; sub { fc } });
 $csv-&gt;header ($fh, { munge_column_names =&gt; sub { &quot;column_&quot;.$col++ } });
 $csv-&gt;header ($fh, { munge_column_names =&gt; sub { lc (s/\W+/_/gr) } });
    </pre> <p>As this callback is called in a &quot;map&quot;, you can use $_ directly.</p> </dd>
</dl> 
<dl> 
<dt>set_column_names</dt> 
<dd> <pre> $csv-&gt;header ($fh, { set_column_names =&gt; 1 });
    </pre> <p>The default is to set the instances column names using &quot;column_names&quot; if the method is successful, so subsequent calls to &quot;getline_hr&quot; can return a hash. Disable setting the header can be forced by using a false value for this option.</p> <p>As described in &quot;return value&quot; above, content is lost in scalar context.</p> </dd>
</dl>
<p><i>Validation</i></p>
<p>When receiving CSV files from external sources, this method can be used to protect against changes in the layout by restricting to known headers (and typos in the header fields).</p>

<pre> my %known = (
     &quot;record key&quot; =&gt; &quot;c_rec&quot;,
     &quot;rec id&quot;     =&gt; &quot;c_rec&quot;,
     &quot;id_rec&quot;     =&gt; &quot;c_rec&quot;,
     &quot;kode&quot;       =&gt; &quot;code&quot;,
     &quot;code&quot;       =&gt; &quot;code&quot;,
     &quot;vaule&quot;      =&gt; &quot;value&quot;,
     &quot;value&quot;      =&gt; &quot;value&quot;,
     );
 my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 open my $fh, &quot;&lt;&quot;, $source or die &quot;$source: $!&quot;;
 $csv-&gt;header ($fh, { munge_column_names =&gt; sub {
     s/\s+$//;
     s/^\s+//;
     $known{lc $_} or die &quot;Unknown column '$_' in $source&quot;;
     }});
 while (my $row = $csv-&gt;getline_hr ($fh)) {
     say join &quot;\t&quot;, $row-&gt;{c_rec}, $row-&gt;{code}, $row-&gt;{value};
     }
</pre> <h3>bind_columns</h3>
<p>Takes a list of scalar references to be used for output with &quot;print&quot; or to store in the fields fetched by &quot;getline&quot;. When you do not pass enough references to store the fetched fields in, &quot;getline&quot; will fail with error 3006. If you pass more than there are fields to return, the content of the remaining references is left untouched. Under &quot;strict&quot; the two should match, otherwise &quot;getline&quot; will fail with error 2014.</p>

<pre> $csv-&gt;bind_columns (\$code, \$name, \$price, \$description);
 while ($csv-&gt;getline ($fh)) {
     print &quot;The price of a $name is \x{20ac} $price\n&quot;;
     }
</pre>
<p>To reset or clear all column binding, call &quot;bind_columns&quot; with the single argument &quot;undef&quot;. This will also clear column names.</p>

<pre> $csv-&gt;bind_columns (undef);
</pre>
<p>If no arguments are passed at all, &quot;bind_columns&quot; will return the list of current bindings or &quot;undef&quot; if no binds are active.</p>
<p>Note that in parsing with &quot;bind_columns&quot;, the fields are set on the fly. That implies that if the third field of a row causes an error (or this row has just two fields where the previous row had more), the first two fields already have been assigned the values of the current row, while the rest of the fields will still hold the values of the previous row. If you want the parser to fail in these cases, use the &quot;strict&quot; attribute.</p> <h3>eof</h3>
<pre> $eof = $csv-&gt;eof ();
</pre>
<p>If &quot;parse&quot; or &quot;getline&quot; was used with an IO stream, this method will return true (1) if the last call hit end of file, otherwise it will return false (''). This is useful to see the difference between a failure and end of file.</p>
<p>Note that if the parsing of the last line caused an error, &quot;eof&quot; is still true. That means that if you are <i>not</i> using &quot;auto_diag&quot;, an idiom like</p>

<pre> while (my $row = $csv-&gt;getline ($fh)) {
     # ...
     }
 $csv-&gt;eof or $csv-&gt;error_diag;
</pre>
<p>will <i>not</i> report the error. You would have to change that to</p>

<pre> while (my $row = $csv-&gt;getline ($fh)) {
     # ...
     }
 +$csv-&gt;error_diag and $csv-&gt;error_diag;
</pre> <h3>types</h3>
<pre> $csv-&gt;types (\@tref);
</pre>
<p>This method is used to force that (all) columns are of a given type. For example, if you have an integer column, two columns with doubles and a string column, then you might do a</p>

<pre> $csv-&gt;types ([Text::CSV_XS::IV (),
               Text::CSV_XS::NV (),
               Text::CSV_XS::NV (),
               Text::CSV_XS::PV ()]);
</pre>
<p>Column types are used only for <i>decoding</i> columns while parsing, in other words by the &quot;parse&quot; and &quot;getline&quot; methods.</p>
<p>You can unset column types by doing a</p>

<pre> $csv-&gt;types (undef);
</pre>
<p>or fetch the current type settings with</p>

<pre> $types = $csv-&gt;types ();
</pre>
<dl> 
<dt>IV</dt> 
 
<dt>CSV_TYPE_IV</dt> 
<dd>Set field type to integer.</dd> 
<dt>NV</dt> 
 
<dt>CSV_TYPE_NV</dt> 
<dd>Set field type to numeric/float.</dd> 
<dt>PV</dt> 
 
<dt>CSV_TYPE_PV</dt> 
<dd>Set field type to string.</dd>
</dl> <h3>fields</h3>
<pre> @columns = $csv-&gt;fields ();
</pre>
<p>This method returns the input to &quot;combine&quot; or the resultant decomposed fields of a successful &quot;parse&quot;, whichever was called more recently.</p>
<p>Note that the return value is undefined after using &quot;getline&quot;, which does not fill the data structures returned by &quot;parse&quot;.</p> <h3>meta_info</h3>
<pre> @flags = $csv-&gt;meta_info ();
</pre>
<p>This method returns the &quot;flags&quot; of the input to &quot;combine&quot; or the flags of the resultant decomposed fields of &quot;parse&quot;, whichever was called more recently.</p>
<p>For each field, a meta_info field will hold flags that inform something about the field returned by the &quot;fields&quot; method or passed to the &quot;combine&quot; method. The flags are bit-wise-&quot;or&quot;'d like:</p>
<dl> 
<dt>0x0001</dt> 
 
<dt>&quot;CSV_FLAGS_IS_QUOTED&quot;</dt> 
<dd>The field was quoted.</dd> 
<dt>0x0002</dt> 
 
<dt>&quot;CSV_FLAGS_IS_BINARY&quot;</dt> 
<dd>The field was binary.</dd> 
<dt>0x0004</dt> 
 
<dt>&quot;CSV_FLAGS_ERROR_IN_FIELD&quot;</dt> 
<dd>The field was invalid. <p>Currently only used when &quot;allow_loose_quotes&quot; is active.</p> </dd> 
<dt>0x0010</dt> 
 
<dt>&quot;CSV_FLAGS_IS_MISSING&quot;</dt> 
<dd>The field was missing.</dd>
</dl>
<p>See the &quot;is_***&quot; methods below.</p> <h3>is_quoted</h3>
<pre> my $quoted = $csv-&gt;is_quoted ($column_idx);
</pre>
<p>where $column_idx is the (zero-based) index of the column in the last result of &quot;parse&quot;.</p>
<p>This returns a true value if the data in the indicated column was enclosed in &quot;quote_char&quot; quotes. This might be important for fields where content &quot;,20070108,&quot; is to be treated as a numeric value, and where &quot;,&quot;20070108&quot;,&quot; is explicitly marked as character string data.</p>
<p>This method is only valid when &quot;keep_meta_info&quot; is set to a true value.</p> <h3>is_binary</h3>
<pre> my $binary = $csv-&gt;is_binary ($column_idx);
</pre>
<p>where $column_idx is the (zero-based) index of the column in the last result of &quot;parse&quot;.</p>
<p>This returns a true value if the data in the indicated column contained any byte in the range &quot;[\x00-\x08,\x10-\x1F,\x7F-\xFF]&quot;.</p>
<p>This method is only valid when &quot;keep_meta_info&quot; is set to a true value.</p> <h3>is_missing</h3>
<pre> my $missing = $csv-&gt;is_missing ($column_idx);
</pre>
<p>where $column_idx is the (zero-based) index of the column in the last result of &quot;getline_hr&quot;.</p>

<pre> $csv-&gt;keep_meta_info (1);
 while (my $hr = $csv-&gt;getline_hr ($fh)) {
     $csv-&gt;is_missing (0) and next; # This was an empty line
     }
</pre>
<p>When using &quot;getline_hr&quot;, it is impossible to tell if the parsed fields are &quot;undef&quot; because they where not filled in the &quot;CSV&quot; stream or because they were not read at all, as <b>all</b> the fields defined by &quot;column_names&quot; are set in the hash-ref. If you still need to know if all fields in each row are provided, you should enable &quot;keep_meta_info&quot; so you can check the flags.</p>
<p>If &quot;keep_meta_info&quot; is &quot;false&quot;, &quot;is_missing&quot; will always return &quot;undef&quot;, regardless of $column_idx being valid or not. If this attribute is &quot;true&quot; it will return either 0 (the field is present) or 1 (the field is missing).</p>
<p>A special case is the empty line. If the line is completely empty - after dealing with the flags - this is still a valid CSV line: it is a record of just one single empty field. However, if &quot;keep_meta_info&quot; is set, invoking &quot;is_missing&quot; with index 0 will now return true.</p> <h3>status</h3>
<pre> $status = $csv-&gt;status ();
</pre>
<p>This method returns the status of the last invoked &quot;combine&quot; or &quot;parse&quot; call. Status is success (true: 1) or failure (false: &quot;undef&quot; or 0).</p>
<p>Note that as this only keeps track of the status of above mentioned methods, you are probably looking for &quot;error_diag&quot; instead.</p> <h3>error_input</h3>
<pre> $bad_argument = $csv-&gt;error_input ();
</pre>
<p>This method returns the erroneous argument (if it exists) of &quot;combine&quot; or &quot;parse&quot;, whichever was called more recently. If the last invocation was successful, &quot;error_input&quot; will return &quot;undef&quot;.</p>
<p>Depending on the type of error, it <i>might</i> also hold the data for the last error-input of &quot;getline&quot;.</p> <h3>error_diag</h3>
<pre> Text::CSV_XS-&gt;error_diag ();
 $csv-&gt;error_diag ();
 $error_code               = 0  + $csv-&gt;error_diag ();
 $error_str                = &quot;&quot; . $csv-&gt;error_diag ();
 ($cde, $str, $pos, $rec, $fld, $xs) = $csv-&gt;error_diag ();
</pre>
<p>If (and only if) an error occurred, this function returns the diagnostics of that error.</p>
<p>If called in void context, this will print the internal error code and the associated error message to STDERR.</p>
<p>If called in list context, this will return the error code and the error message in that order. If the last error was from parsing, the rest of the values returned are a best guess at the location within the line that was being parsed. Their values are 1-based. The position currently is index of the byte at which the parsing failed in the current record. It might change to be the index of the current character in a later release. The records is the index of the record parsed by the csv instance. The field number is the index of the field the parser thinks it is currently trying to parse. See <i>examples/csv-check</i> for how this can be used. If $xs is set, it is the line number in XS where the error was triggered (for debugging). &quot;XS&quot; will show in void context only when &quot;diag_verbose&quot; is set.</p>
<p>If called in scalar context, it will return the diagnostics in a single scalar, a-la $!. It will contain the error code in numeric context, and the diagnostics message in string context.</p>
<p>When called as a class method or a direct function call, the diagnostics are that of the last &quot;new&quot; call.</p>
<p><i>_cache_diag</i></p>
<p>Note: This is an internal function only, and output cannot be relied upon. Use at own risk.</p>
<p>If debugging beyond what &quot;error_diag&quot; is able to show, the internal cache can be shown with this function.</p>

<pre> # Something failed ..
 $csv-&gt;error_diag;
 $csv-&gt;_cache_diag ();
</pre> <h3>record_number</h3>
<pre> $recno = $csv-&gt;record_number ();
</pre>
<p>Returns the records parsed by this csv instance. This value should be more accurate than $. when embedded newlines come in play. Records written by this instance are not counted.</p> <h3>SetDiag</h3>
<pre> $csv-&gt;SetDiag (0);
</pre>
<p>Use to reset the diagnostics if you are dealing with errors.</p> <h2>IMPORTS/EXPORTS</h2>
<p>By default none of these are exported.</p>
<dl> 
<dt>csv</dt> 
<dd> <pre> use Text::CSV_XS qw( csv );
    </pre> <p>Import the function &quot;csv&quot; function. See below.</p> </dd> 
<dt>:CONSTANTS</dt> 
<dd> <pre> use Text::CSV_XS qw( :CONSTANTS );
    </pre> <p>Import module constants &quot;CSV_FLAGS_IS_QUOTED&quot;, &quot;CSV_FLAGS_IS_BINARY&quot;, &quot;CSV_FLAGS_ERROR_IN_FIELD&quot;, &quot;CSV_FLAGS_IS_MISSING&quot;, &quot;CSV_TYPE_PV&quot;, &quot;CSV_TYPE_IV&quot;, and &quot;CSV_TYPE_NV&quot;. Each can be imported alone</p>  <pre> use Text::CSV_XS qw( CSV_FLAS_IS_BINARY CSV_TYPE_NV );
    </pre> </dd>
</dl> <h2>FUNCTIONS</h2> <h3>csv</h3>
<p>This function is not exported by default and should be explicitly requested:</p>

<pre> use Text::CSV_XS qw( csv );
</pre>
<p>This is a high-level function that aims at simple (user) interfaces. This can be used to read/parse a &quot;CSV&quot; file or stream (the default behavior) or to produce a file or write to a stream (define the &quot;out&quot; attribute). It returns an array- or hash-reference on parsing (or &quot;undef&quot; on fail) or the numeric value of &quot;error_diag&quot; on writing. When this function fails you can get to the error using the class call to &quot;error_diag&quot;</p>

<pre> my $aoa = csv (in =&gt; &quot;test.csv&quot;) or
     die Text::CSV_XS-&gt;error_diag;
</pre>
<p>Note that failure here is the inability to start the parser, like when the input does not exist or the arguments are unknown or conflicting. Run-time parsing errors will return a valid reference, which can be empty, but still contains all results up till the error. See &quot;on_error&quot;.</p>
<p>This function takes the arguments as key-value pairs. This can be passed as a list or as an anonymous hash:</p>

<pre> my $aoa = csv (  in =&gt; &quot;test.csv&quot;, sep_char =&gt; &quot;;&quot;);
 my $aoh = csv ({ in =&gt; $fh, headers =&gt; &quot;auto&quot; });
</pre>
<p>The arguments passed consist of two parts: the arguments to &quot;csv&quot; itself and the optional attributes to the &quot;CSV&quot; object used inside the function as enumerated and explained in &quot;new&quot;.</p>
<p>If not overridden, the default option used for CSV is</p>

<pre> auto_diag   =&gt; 1
 escape_null =&gt; 0
 strict_eol  =&gt; 1
</pre>
<p>The option that is always set and cannot be altered is</p>

<pre> binary      =&gt; 1
</pre>
<p>As this function will likely be used in one-liners, it allows &quot;quote&quot; to be abbreviated as &quot;quo&quot;, and &quot;escape_char&quot; to be abbreviated as &quot;esc&quot; or &quot;escape&quot;.</p>
<p>Alternative invocations:</p>

<pre> my $aoa = Text::CSV_XS::csv (in =&gt; &quot;file.csv&quot;);
 my $csv = Text::CSV_XS-&gt;new ();
 my $aoa = $csv-&gt;csv (in =&gt; &quot;file.csv&quot;);
</pre>
<p>In the latter case, the object attributes are used from the existing object and the attribute arguments in the function call are ignored:</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ sep_char =&gt; &quot;;&quot; });
 my $aoh = $csv-&gt;csv (in =&gt; &quot;file.csv&quot;, bom =&gt; 1);
</pre>
<p>will parse using &quot;;&quot; as &quot;sep_char&quot;, not &quot;,&quot;.</p>
<p><i>in</i></p>
<p>Used to specify the source. &quot;in&quot; can be a file name (e.g. &quot;file.csv&quot;), which will be opened for reading and closed when finished, a file handle (e.g. $fh or &quot;FH&quot;), a reference to a glob (e.g. &quot;\*ARGV&quot;), the glob itself (e.g. *STDIN), or a reference to a scalar (e.g. &quot;\q{1,2,&quot;csv&quot;}&quot;).</p>
<p>When used with &quot;out&quot;, &quot;in&quot; should be a reference to a CSV structure (AoA or AoH) or a CODE-ref that returns an array-reference or a hash-reference. The code-ref will be invoked with no arguments.</p>

<pre> my $aoa = csv (in =&gt; &quot;file.csv&quot;);
 open my $fh, &quot;&lt;&quot;, &quot;file.csv&quot;;
 my $aoa = csv (in =&gt; $fh);
 my $csv = [ [qw( Foo Bar )], [ 1, 2 ], [ 2, 3 ]];
 my $err = csv (in =&gt; $csv, out =&gt; &quot;file.csv&quot;);
</pre>
<p>If called in void context without the &quot;out&quot; attribute, the resulting ref will be used as input to a subsequent call to csv:</p>

<pre> csv (in =&gt; &quot;file.csv&quot;, filter =&gt; { 2 =&gt; sub { length &gt; 2 }})
</pre>
<p>will be a shortcut to</p>

<pre> csv (in =&gt; csv (in =&gt; &quot;file.csv&quot;, filter =&gt; { 2 =&gt; sub { length &gt; 2 }}))
</pre>
<p>where, in the absence of the &quot;out&quot; attribute, this is a shortcut to</p>

<pre> csv (in  =&gt; csv (in =&gt; &quot;file.csv&quot;, filter =&gt; { 2 =&gt; sub { length &gt; 2 }}),
      out =&gt; *STDOUT)
</pre>
<p><i>out</i></p>

<pre> csv (in =&gt; $aoa,  out =&gt; &quot;file.csv&quot;);
 csv (in =&gt; $aoa,  out =&gt; $fh);
 csv (in =&gt; $aoa,  out =&gt;   STDOUT);
 csv (in =&gt; $aoa,  out =&gt;  *STDOUT);
 csv (in =&gt; $aoa,  out =&gt; \*STDOUT);
 csv (in =&gt; $aoa,  out =&gt; \my $data);
 csv (in =&gt; $aoa,  out =&gt;  undef);
 csv (in =&gt; $aoa,  out =&gt; \&quot;skip&quot;);
 csv (in =&gt; $fh,   out =&gt; \@aoa);
 csv (in =&gt; $fh,   out =&gt; \@aoh, bom =&gt; 1);
 csv (in =&gt; $fh,   out =&gt; \%hsh, key =&gt; &quot;key&quot;);
 csv (in =&gt; $file, out =&gt; $file);
 csv (in =&gt; $file, out =&gt; $fh);
 csv (in =&gt; $fh,   out =&gt; $file);
 csv (in =&gt; $fh,   out =&gt; $fh);
</pre>
<p>In output mode, the default CSV options when producing CSV are</p>

<pre> eol       =&gt; &quot;\r\n&quot;
</pre>
<p>The &quot;fragment&quot; attribute is ignored in output mode.</p>
<p>&quot;out&quot; can be a file name (e.g. &quot;file.csv&quot;), which will be opened for writing and closed when finished, a file handle (e.g. $fh or &quot;FH&quot;), a reference to a glob (e.g. &quot;\*STDOUT&quot;), the glob itself (e.g. *STDOUT), or a reference to a scalar (e.g. &quot;\my $data&quot;).</p>

<pre> csv (in =&gt; sub { $sth-&gt;fetch },            out =&gt; &quot;dump.csv&quot;);
 csv (in =&gt; sub { $sth-&gt;fetchrow_hashref }, out =&gt; &quot;dump.csv&quot;,
      headers =&gt; $sth-&gt;{NAME_lc});
</pre>
<p>When a code-ref is used for &quot;in&quot;, the output is generated per invocation, so no buffering is involved. This implies that there is no size restriction on the number of records. The &quot;csv&quot; function ends when the coderef returns a false value.</p>
<p>If &quot;out&quot; is set to a reference of the literal string &quot;skip&quot;, the output will be suppressed completely, which might be useful in combination with a filter for side effects only.</p>

<pre> my %cache;
 csv (in    =&gt; &quot;dump.csv&quot;,
      out   =&gt; \&quot;skip&quot;,
      on_in =&gt; sub { $cache{$_[1][1]}++ });
</pre>
<p>Currently, setting &quot;out&quot; to any false value (&quot;undef&quot;, &quot;&quot;, 0) will be equivalent to &quot;\&quot;skip&quot;&quot;.</p>
<p>If the &quot;in&quot; argument point to something to parse, and the &quot;out&quot; is set to a reference to an &quot;ARRAY&quot; or a &quot;HASH&quot;, the output is appended to the data in the existing reference. The result of the parse should match what exists in the reference passed. This might come handy when you have to parse a set of files with similar content (like data stored per period) and you want to collect that into a single data structure:</p>

<pre> my %hash;
 csv (in =&gt; $_, out =&gt; \%hash, key =&gt; &quot;id&quot;) for sort glob &quot;foo-[0-9]*.csv&quot;;
 my @list; # List of arrays
 csv (in =&gt; $_, out =&gt; \@list)              for sort glob &quot;foo-[0-9]*.csv&quot;;
 my @list; # List of hashes
 csv (in =&gt; $_, out =&gt; \@list, bom =&gt; 1)    for sort glob &quot;foo-[0-9]*.csv&quot;;
</pre>
<p>Streaming</p>
<p>If <b>both</b> &quot;in&quot; and &quot;out&quot; are files, file handles or globs, streaming is enforced by injecting an &quot;after_parse&quot; callback that immediately uses the &quot;say ()&quot; method of the same instance to output the result and then rejects the record.</p>
<p>If a &quot;after_parse&quot; was already passed as attribute, that will be included in the injected call. If &quot;on_in&quot; was passed and &quot;after_parse&quot; was not, it will be used instead. If both were passed, &quot;on_in&quot; is ignored.</p>
<p>The EOL of the first record of the &quot;in&quot; source is consistently used as EOL for all records in the &quot;out&quot; destination.</p>
<p>The &quot;filter&quot; attribute is not available.</p>
<p>All other attributes are shared for &quot;in&quot; and &quot;out&quot;, so you cannot define different encodings for &quot;in&quot; and &quot;out&quot;. You need to pass a $fh, where &quot;binmode&quot; was used to apply the encoding layers.</p>
<p>Note that this is work in progress and things might change.</p>
<p><i>encoding</i></p>
<p>If passed, it should be an encoding accepted by the :encoding() option to &quot;open&quot;. There is no default value. &quot;encoding&quot; can be abbreviated to &quot;enc&quot; for ease of use in command line invocations.</p>
<p>If &quot;encoding&quot; is set to the literal value &quot;auto&quot;, the method &quot;header&quot; will be invoked on the opened stream to check if there is a BOM and set the encoding accordingly. This is equal to passing a true value in the option &quot;detect_bom&quot;.</p>
<p>Encodings can be stacked, as supported by &quot;binmode&quot;:</p>

<pre> # Using PerlIO::via::gzip
 csv (in       =&gt; \@csv,
      out      =&gt; &quot;test.csv:via.gz&quot;,
      encoding =&gt; &quot;:via(gzip):encoding(utf-8)&quot;,
      );
 $aoa = csv (in =&gt; &quot;test.csv:via.gz&quot;,  encoding =&gt; &quot;:via(gzip)&quot;);
 # Using PerlIO::gzip
 csv (in       =&gt; \@csv,
      out      =&gt; &quot;test.csv:via.gz&quot;,
      encoding =&gt; &quot;:gzip:encoding(utf-8)&quot;,
      );
 $aoa = csv (in =&gt; &quot;test.csv:gzip.gz&quot;, encoding =&gt; &quot;:gzip&quot;);
</pre>
<p><i>detect_bom</i></p>
<p>If &quot;detect_bom&quot; is given, the method &quot;header&quot; will be invoked on the opened stream to check if there is a BOM and set the encoding accordingly. Note that the attribute &quot;headers&quot; can be used to overrule the default behavior of how that method automatically sets the attribute.</p>
<p>&quot;detect_bom&quot; can be abbreviated to &quot;bom&quot;.</p>
<p>This is the same as setting &quot;encoding&quot; to &quot;auto&quot;.</p>
<p><i>headers</i></p>
<p>If this attribute is not given, the default behavior is to produce an array of arrays.</p>
<p>If &quot;headers&quot; is supplied, it should be an anonymous list of column names, an anonymous hashref, a coderef, or a literal flag: &quot;auto&quot;, &quot;lc&quot;, &quot;uc&quot;, or &quot;skip&quot;.</p>
<dl> 
<dt>skip</dt> 
<dd>When &quot;skip&quot; is used, the header will not be included in the output.  <pre> my $aoa = csv (in =&gt; $fh, headers =&gt; &quot;skip&quot;);
    </pre> <p>&quot;skip&quot; is invalid/ignored in combinations with &quot;detect_bom&quot;.</p> </dd> 
<dt>auto</dt> 
<dd>If &quot;auto&quot; is used, the first line of the &quot;CSV&quot; source will be read as the list of field headers and used to produce an array of hashes.  <pre> my $aoh = csv (in =&gt; $fh, headers =&gt; &quot;auto&quot;);
    </pre> </dd> 
<dt>lc</dt> 
<dd>If &quot;lc&quot; is used, the first line of the &quot;CSV&quot; source will be read as the list of field headers mapped to lower case and used to produce an array of hashes. This is a variation of &quot;auto&quot;.  <pre> my $aoh = csv (in =&gt; $fh, headers =&gt; &quot;lc&quot;);
    </pre> </dd> 
<dt>uc</dt> 
<dd>If &quot;uc&quot; is used, the first line of the &quot;CSV&quot; source will be read as the list of field headers mapped to upper case and used to produce an array of hashes. This is a variation of &quot;auto&quot;.  <pre> my $aoh = csv (in =&gt; $fh, headers =&gt; &quot;uc&quot;);
    </pre> </dd> 
<dt>CODE</dt> 
<dd>If a coderef is used, the first line of the &quot;CSV&quot; source will be read as the list of mangled field headers in which each field is passed as the only argument to the coderef. This list is used to produce an array of hashes.  <pre> my $aoh = csv (in      =&gt; $fh,
                headers =&gt; sub { lc ($_[0]) =~ s/kode/code/gr });
    </pre> <p>this example is a variation of using &quot;lc&quot; where all occurrences of &quot;kode&quot; are replaced with &quot;code&quot;.</p> </dd> 
<dt>ARRAY</dt> 
<dd>If &quot;headers&quot; is an anonymous list, the entries in the list will be used as field names. The first line is considered data instead of headers.  <pre> my $aoh = csv (in =&gt; $fh, headers =&gt; [qw( Foo Bar )]);
 csv (in =&gt; $aoa, out =&gt; $fh, headers =&gt; [qw( code description price )]);
    </pre> </dd> 
<dt>HASH</dt> 
<dd>If &quot;headers&quot; is a hash reference, this implies &quot;auto&quot;, but header fields that exist as key in the hashref will be replaced by the value for that key. Given a CSV file like  <pre> post-kode,city,name,id number,fubble
 1234AA,Duckstad,Donald,13,&quot;X313DF&quot;
    </pre> <p>using</p>  <pre> csv (headers =&gt; { &quot;post-kode&quot; =&gt; &quot;pc&quot;, &quot;id number&quot; =&gt; &quot;ID&quot; }, ...
    </pre> <p>will return an entry like</p>  <pre> { pc     =&gt; &quot;1234AA&quot;,
   city   =&gt; &quot;Duckstad&quot;,
   name   =&gt; &quot;Donald&quot;,
   ID     =&gt; &quot;13&quot;,
   fubble =&gt; &quot;X313DF&quot;,
   }
    </pre> </dd>
</dl>
<p>See also &quot;munge_column_names&quot; and &quot;set_column_names&quot;.</p>
<p><i>munge_column_names</i></p>
<p>If &quot;munge_column_names&quot; is set, the method &quot;header&quot; is invoked on the opened stream with all matching arguments to detect and set the headers.</p>
<p>&quot;munge_column_names&quot; can be abbreviated to &quot;munge&quot;.</p>
<p><i>key</i></p>
<p>If passed, will default &quot;headers&quot; to &quot;auto&quot; and return a hashref instead of an array of hashes. Allowed values are simple scalars or array-references where the first element is the joiner and the rest are the fields to join to combine the key.</p>

<pre> my $ref = csv (in =&gt; &quot;test.csv&quot;, key =&gt; &quot;code&quot;);
 my $ref = csv (in =&gt; &quot;test.csv&quot;, key =&gt; [ &quot;:&quot; =&gt; &quot;code&quot;, &quot;color&quot; ]);
</pre>
<p>with test.csv like</p>

<pre> code,product,price,color
 1,pc,850,gray
 2,keyboard,12,white
 3,mouse,5,black
</pre>
<p>the first example will return</p>

<pre>  { 1   =&gt; {
        code    =&gt; 1,
        color   =&gt; 'gray',
        price   =&gt; 850,
        product =&gt; 'pc'
        },
    2   =&gt; {
        code    =&gt; 2,
        color   =&gt; 'white',
        price   =&gt; 12,
        product =&gt; 'keyboard'
        },
    3   =&gt; {
        code    =&gt; 3,
        color   =&gt; 'black',
        price   =&gt; 5,
        product =&gt; 'mouse'
        }
    }
</pre>
<p>the second example will return</p>

<pre>  { &quot;1:gray&quot;    =&gt; {
        code    =&gt; 1,
        color   =&gt; 'gray',
        price   =&gt; 850,
        product =&gt; 'pc'
        },
    &quot;2:white&quot;   =&gt; {
        code    =&gt; 2,
        color   =&gt; 'white',
        price   =&gt; 12,
        product =&gt; 'keyboard'
        },
    &quot;3:black&quot;   =&gt; {
        code    =&gt; 3,
        color   =&gt; 'black',
        price   =&gt; 5,
        product =&gt; 'mouse'
        }
    }
</pre>
<p>The &quot;key&quot; attribute can be combined with &quot;headers&quot; for &quot;CSV&quot; date that has no header line, like</p>

<pre> my $ref = csv (
     in      =&gt; &quot;foo.csv&quot;,
     headers =&gt; [qw( c_foo foo bar description stock )],
     key     =&gt;     &quot;c_foo&quot;,
     );
</pre>
<p><i>value</i></p>
<p>Used to create key-value hashes.</p>
<p>Only allowed when &quot;key&quot; is valid. A &quot;value&quot; can be either a single column label or an anonymous list of column labels. In the first case, the value will be a simple scalar value, in the latter case, it will be a hashref.</p>

<pre> my $ref = csv (in =&gt; &quot;test.csv&quot;, key   =&gt; &quot;code&quot;,
                                  value =&gt; &quot;price&quot;);
 my $ref = csv (in =&gt; &quot;test.csv&quot;, key   =&gt; &quot;code&quot;,
                                  value =&gt; [ &quot;product&quot;, &quot;price&quot; ]);
 my $ref = csv (in =&gt; &quot;test.csv&quot;, key   =&gt; [ &quot;:&quot; =&gt; &quot;code&quot;, &quot;color&quot; ],
                                  value =&gt; &quot;price&quot;);
 my $ref = csv (in =&gt; &quot;test.csv&quot;, key   =&gt; [ &quot;:&quot; =&gt; &quot;code&quot;, &quot;color&quot; ],
                                  value =&gt; [ &quot;product&quot;, &quot;price&quot; ]);
</pre>
<p>with test.csv like</p>

<pre> code,product,price,color
 1,pc,850,gray
 2,keyboard,12,white
 3,mouse,5,black
</pre>
<p>the first example will return</p>

<pre>  { 1 =&gt; 850,
    2 =&gt;  12,
    3 =&gt;   5,
    }
</pre>
<p>the second example will return</p>

<pre>  { 1   =&gt; {
        price   =&gt; 850,
        product =&gt; 'pc'
        },
    2   =&gt; {
        price   =&gt; 12,
        product =&gt; 'keyboard'
        },
    3   =&gt; {
        price   =&gt; 5,
        product =&gt; 'mouse'
        }
    }
</pre>
<p>the third example will return</p>

<pre>  { &quot;1:gray&quot;    =&gt; 850,
    &quot;2:white&quot;   =&gt;  12,
    &quot;3:black&quot;   =&gt;   5,
    }
</pre>
<p>the fourth example will return</p>

<pre>  { &quot;1:gray&quot;    =&gt; {
        price   =&gt; 850,
        product =&gt; 'pc'
        },
    &quot;2:white&quot;   =&gt; {
        price   =&gt; 12,
        product =&gt; 'keyboard'
        },
    &quot;3:black&quot;   =&gt; {
        price   =&gt; 5,
        product =&gt; 'mouse'
        }
    }
</pre>
<p><i>keep_headers</i></p>
<p>When using hashes, keep the column names into the arrayref passed, so all headers are available after the call in the original order.</p>

<pre> my $aoh = csv (in =&gt; &quot;file.csv&quot;, keep_headers =&gt; \my @hdr);
</pre>
<p>This attribute can be abbreviated to &quot;kh&quot; or passed as &quot;keep_column_names&quot;.</p>
<p>This attribute implies a default of &quot;auto&quot; for the &quot;headers&quot; attribute.</p>

<p>The headers can also be kept internally to keep stable header order:</p>

<pre> csv (in      =&gt; csv (in =&gt; &quot;file.csv&quot;, kh =&gt; &quot;internal&quot;),
      out     =&gt; &quot;new.csv&quot;,
      kh      =&gt; &quot;internal&quot;);
</pre>
<p>where &quot;internal&quot; can also be 1, &quot;yes&quot;, or &quot;true&quot;. This is similar to</p>

<pre> my @h;
 csv (in      =&gt; csv (in =&gt; &quot;file.csv&quot;, kh =&gt; \@h),
      out     =&gt; &quot;new.csv&quot;,
      headers =&gt; \@h);
</pre>
<p><i>fragment</i></p>
<p>Only output the fragment as defined in the &quot;fragment&quot; method. This option is ignored when <i>generating</i> &quot;CSV&quot;. See &quot;out&quot;.</p>
<p>Combining all of them could give something like</p>

<pre> use Text::CSV_XS qw( csv );
 my $aoh = csv (
     in       =&gt; &quot;test.txt&quot;,
     encoding =&gt; &quot;utf-8&quot;,
     headers  =&gt; &quot;auto&quot;,
     sep_char =&gt; &quot;|&quot;,
     fragment =&gt; &quot;row=3;6-9;15-*&quot;,
     );
 say $aoh-&gt;[15]{Foo};
</pre>
<p><i>sep_set</i></p>
<p>If &quot;sep_set&quot; is set, the method &quot;header&quot; is invoked on the opened stream to detect and set &quot;sep_char&quot; with the given set.</p>
<p>&quot;sep_set&quot; can be abbreviated to &quot;seps&quot;. If neither &quot;sep_set&quot; not &quot;seps&quot; is given, but &quot;sep&quot; is defined, &quot;sep_set&quot; defaults to &quot;[ sep ]&quot;. This is only supported for perl version 5.10 and up.</p>
<p>Note that as the &quot;header&quot; method is invoked, its default is to also set the headers.</p>
<p><i>set_column_names</i></p>
<p>If &quot;set_column_names&quot; is passed, the method &quot;header&quot; is invoked on the opened stream with all arguments meant for &quot;header&quot;.</p>
<p>If &quot;set_column_names&quot; is passed as a false value, the content of the first row is only preserved if the output is AoA:</p>
<p>With an input-file like</p>

<pre> bAr,foo
 1,2
 3,4,5
</pre>
<p>This call</p>

<pre> my $aoa = csv (in =&gt; $file, set_column_names =&gt; 0);
</pre>
<p>will result in</p>

<pre> [[ &quot;bar&quot;, &quot;foo&quot;     ],
  [ &quot;1&quot;,   &quot;2&quot;       ],
  [ &quot;3&quot;,   &quot;4&quot;,  &quot;5&quot; ]]
</pre>
<p>and</p>

<pre> my $aoa = csv (in =&gt; $file, set_column_names =&gt; 0, munge =&gt; &quot;none&quot;);
</pre>
<p>will result in</p>

<pre> [[ &quot;bAr&quot;, &quot;foo&quot;     ],
  [ &quot;1&quot;,   &quot;2&quot;       ],
  [ &quot;3&quot;,   &quot;4&quot;,  &quot;5&quot; ]]
</pre>
<p><i>csv</i></p>
<p>The <i>function</i> &quot;csv&quot; can also be called as a method or with an existing Text::CSV_XS object. This could help if the function is to be invoked a lot of times and the overhead of creating the object internally over and over again would be prevented by passing an existing instance.</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 my $aoa = $csv-&gt;csv (in =&gt; $fh);
 my $aoa = csv (in =&gt; $fh, csv =&gt; $csv);
</pre>
<p>both act the same. Running this 20000 times on a 20 lines CSV file, showed a 53% speedup.</p> <h3>Callbacks</h3>
<p>Callbacks enable actions triggered from the <i>inside</i> of Text::CSV_XS.</p>
<p>While most of what this enables can easily be done in an unrolled loop as described in the &quot;SYNOPSIS&quot; callbacks can be used to meet special demands or enhance the &quot;csv&quot; function.</p>
<dl> 
<dt>error</dt> 
<dd> <pre> $csv-&gt;callbacks (error =&gt; sub { $csv-&gt;SetDiag (0) });
    </pre> <p>the &quot;error&quot; callback is invoked when an error occurs, but <i>only</i> when &quot;auto_diag&quot; is set to a true value. A callback is invoked with the values returned by &quot;error_diag&quot;:</p>  <pre> my ($c, $s);
 sub ignore3006 {
     my ($err, $msg, $pos, $recno, $fldno) = @_;
     if ($err == 3006) {
         # ignore this error
         ($c, $s) = (undef, undef);
         Text::CSV_XS-&gt;SetDiag (0);
         }
     # Any other error
     return;
     } # ignore3006
 $csv-&gt;callbacks (error =&gt; \&amp;ignore3006);
 $csv-&gt;bind_columns (\$c, \$s);
 while ($csv-&gt;getline ($fh)) {
     # Error 3006 will not stop the loop
     }
    </pre> </dd> 
<dt>after_parse</dt> 
<dd> <pre> $csv-&gt;callbacks (after_parse =&gt; sub { push @{$_[1]}, &quot;NEW&quot; });
 while (my $row = $csv-&gt;getline ($fh)) {
     $row-&gt;[-1] eq &quot;NEW&quot;;
     }
    </pre> <p>This callback is invoked after parsing with &quot;getline&quot; only if no error occurred. The callback is invoked with two arguments: the current &quot;CSV&quot; parser object and an array reference to the fields parsed.</p> <p>The return code of the callback is ignored unless it is a reference to the string &quot;skip&quot;, in which case the record will be skipped in &quot;getline_all&quot;.</p>  <pre> sub add_from_db {
     my ($csv, $row) = @_;
     $sth-&gt;execute ($row-&gt;[4]);
     push @$row, $sth-&gt;fetchrow_array;
     } # add_from_db
 my $aoa = csv (in =&gt; &quot;file.csv&quot;, callbacks =&gt; {
     after_parse =&gt; \&amp;add_from_db });
    </pre> <p>This hook can be used for validation:</p> </dd>
</dl> <dl> 
<dt>FAIL</dt> 
<dd>Die if any of the records does not validate a rule:  <pre> after_parse =&gt; sub {
     $_[1][4] =~ m/^[0-9]{4}\s?[A-Z]{2}$/ or
         die &quot;5th field does not have a valid Dutch zipcode&quot;;
     }
    </pre> </dd> 
<dt>DEFAULT</dt> 
<dd>Replace invalid fields with a default value:  <pre> after_parse =&gt; sub { $_[1][2] =~ m/^\d+$/ or $_[1][2] = 0 }
    </pre> </dd> 
<dt>SKIP</dt> 
<dd>Skip records that have invalid fields (only applies to &quot;getline_all&quot;):  <pre> after_parse =&gt; sub { $_[1][0] =~ m/^\d+$/ or return \&quot;skip&quot;; }
    </pre> </dd>
</dl> 
<dl> 
<dt>before_print</dt> 
<dd> <pre> my $idx = 1;
 $csv-&gt;callbacks (before_print =&gt; sub { $_[1][0] = $idx++ });
 $csv-&gt;print (*STDOUT, [ 0, $_ ]) for @members;
    </pre> <p>This callback is invoked before printing with &quot;print&quot; only if no error occurred. The callback is invoked with two arguments: the current &quot;CSV&quot; parser object and an array reference to the fields passed.</p> <p>The return code of the callback is ignored.</p>  <pre> sub max_4_fields {
     my ($csv, $row) = @_;
     @$row &gt; 4 and splice @$row, 4;
     } # max_4_fields
 csv (in =&gt; csv (in =&gt; &quot;file.csv&quot;), out =&gt; *STDOUT,
     callbacks =&gt; { before_print =&gt; \&amp;max_4_fields });
    </pre> <p>This callback is not active for &quot;combine&quot;.</p> </dd>
</dl>
<p><i>Callbacks for csv ()</i></p>
<p>The &quot;csv&quot; allows for some callbacks that do not integrate in XS internals but only feature the &quot;csv&quot; function.</p>

<pre>  csv (in        =&gt; &quot;file.csv&quot;,
       callbacks =&gt; {
           filter       =&gt; { 6 =&gt; sub { $_ &gt; 15 } },    # first
           after_parse  =&gt; sub { say &quot;AFTER PARSE&quot;;  }, # first
           after_in     =&gt; sub { say &quot;AFTER IN&quot;;     }, # second
           on_in        =&gt; sub { say &quot;ON IN&quot;;        }, # third
           },
       );
  csv (in        =&gt; $aoh,
       out       =&gt; &quot;file.csv&quot;,
       callbacks =&gt; {
           on_in        =&gt; sub { say &quot;ON IN&quot;;        }, # first
           before_out   =&gt; sub { say &quot;BEFORE OUT&quot;;   }, # second
           before_print =&gt; sub { say &quot;BEFORE PRINT&quot;; }, # third
           },
       );
</pre>
<dl> 
<dt>filter</dt> 
<dd>This callback can be used to filter records. It is called just after a new record has been scanned. The callback accepts a:</dd>
</dl> <dl> 
<dt>hashref</dt> 
<dd>The keys are the index to the row (the field name or field number, 1-based) and the values are subs to return a true or false value.  <pre> csv (in =&gt; &quot;file.csv&quot;, filter =&gt; {
            3 =&gt; sub { m/a/ },       # third field should contain an &quot;a&quot;
            5 =&gt; sub { length &gt; 4 }, # length of the 5th field minimal 5
            });
 csv (in =&gt; &quot;file.csv&quot;, filter =&gt; { foo =&gt; sub { $_ &gt; 4 }});
    </pre> <p>If the keys to the filter hash contain any character that is not a digit it will also implicitly set &quot;headers&quot; to &quot;auto&quot; unless &quot;headers&quot; was already passed as argument. When headers are active, returning an array of hashes, the filter is not applicable to the header itself.</p> <p>All sub results should match, as in AND.</p> <p>The context of the callback sets $_ localized to the field indicated by the filter. The two arguments are as with all other callbacks, so the other fields in the current row can be seen:</p>  <pre> filter =&gt; { 3 =&gt; sub { $_ &gt; 100 ? $_[1][1] =~ m/A/ : $_[1][6] =~ m/B/ }}
    </pre> <p>If the context is set to return a list of hashes (&quot;headers&quot; is defined), the current record will also be available in the localized %_:</p>  <pre> filter =&gt; { 3 =&gt; sub { $_ &gt; 100 &amp;&amp; $_{foo} =~ m/A/ &amp;&amp; $_{bar} &lt; 1000  }}
    </pre> <p>If the filter is used to <i>alter</i> the content by changing $_, make sure that the sub returns true in order not to have that record skipped:</p>  <pre> filter =&gt; { 2 =&gt; sub { $_ = uc }}
    </pre> <p>will upper-case the second field, and then skip it if the resulting content evaluates to false. To always accept, end with truth:</p>  <pre> filter =&gt; { 2 =&gt; sub { $_ = uc; 1 }}
    </pre> </dd> 
<dt>coderef</dt> 
<dd> <pre> csv (in =&gt; &quot;file.csv&quot;, filter =&gt; sub { $n++; 0; });
    </pre> <p>If the argument to &quot;filter&quot; is a coderef, it is an alias or shortcut to a filter on column 0:</p>  <pre> csv (filter =&gt; sub { $n++; 0 });
    </pre> <p>is equal to</p>  <pre> csv (filter =&gt; { 0 =&gt; sub { $n++; 0 });
    </pre> </dd> 
<dt>filter-name</dt> 
<dd> <pre> csv (in =&gt; &quot;file.csv&quot;, filter =&gt; &quot;not_blank&quot;);
 csv (in =&gt; &quot;file.csv&quot;, filter =&gt; &quot;not_empty&quot;);
 csv (in =&gt; &quot;file.csv&quot;, filter =&gt; &quot;filled&quot;);
    </pre> <p>These are predefined filters</p> <p>Given a file like (line numbers prefixed for doc purpose only):</p>  <pre> 1:1,2,3
 2:
 3:,
 4:&quot;&quot;
 5:,,
 6:, ,
 7:&quot;&quot;,
 8:&quot; &quot;
 9:4,5,6
    </pre> </dd>
</dl> <dl> 
<dt>not_blank</dt> 
<dd>Filter out the blank lines <p>This filter is a shortcut for</p>  <pre> filter =&gt; { 0 =&gt; sub { @{$_[1]} &gt; 1 or
             defined $_[1][0] &amp;&amp; $_[1][0] ne &quot;&quot; } }
    </pre> <p>Due to the implementation, it is currently impossible to also filter lines that consists only of a quoted empty field. These lines are also considered blank lines.</p> <p>With the given example, lines 2 and 4 will be skipped.</p> </dd> 
<dt>not_empty</dt> 
<dd>Filter out lines where all the fields are empty. <p>This filter is a shortcut for</p>  <pre> filter =&gt; { 0 =&gt; sub { grep { defined &amp;&amp; $_ ne &quot;&quot; } @{$_[1]} } }
    </pre> <p>A space is not regarded being empty, so given the example data, lines 2, 3, 4, 5, and 7 are skipped.</p> </dd> 
<dt>filled</dt> 
<dd>Filter out lines that have no visible data <p>This filter is a shortcut for</p>  <pre> filter =&gt; { 0 =&gt; sub { grep { defined &amp;&amp; m/\S/ } @{$_[1]} } }
    </pre> <p>This filter rejects all lines that <i>not</i> have at least one field that does not evaluate to the empty string.</p> <p>With the given example data, this filter would skip lines 2 through 8.</p> </dd>
</dl>  <p>One could also use modules like Types::Standard:</p>

<pre> use Types::Standard -types;
 my $type   = Tuple[Str, Str, Int, Bool, Optional[Num]];
 my $check  = $type-&gt;compiled_check;
 # filter with compiled check and warnings
 my $aoa = csv (
    in     =&gt; \$data,
    filter =&gt; {
        0 =&gt; sub {
            my $ok = $check-&gt;($_[1]) or
                warn $type-&gt;get_message ($_[1]), &quot;\n&quot;;
            return $ok;
            },
        },
    );
</pre> <dl> 
<dt>after_in</dt> 
<dd>This callback is invoked for each record after all records have been parsed but before returning the reference to the caller. The hook is invoked with two arguments: the current &quot;CSV&quot; parser object and a reference to the record. The reference can be a reference to a HASH or a reference to an ARRAY as determined by the arguments. <p>This callback can also be passed as an attribute without the &quot;callbacks&quot; wrapper.</p> </dd> 
<dt>before_out</dt> 
<dd>This callback is invoked for each record before the record is printed. The hook is invoked with two arguments: the current &quot;CSV&quot; parser object and a reference to the record. The reference can be a reference to a HASH or a reference to an ARRAY as determined by the arguments. <p>This callback can also be passed as an attribute without the &quot;callbacks&quot; wrapper.</p> <p>This callback makes the row available in %_ if the row is a hashref. In this case %_ is writable and will change the original row.</p> </dd> 
<dt>on_in</dt> 
<dd>This callback acts exactly as the &quot;after_in&quot; or the &quot;before_out&quot; hooks. <p>This callback can also be passed as an attribute without the &quot;callbacks&quot; wrapper.</p> <p>This callback makes the row available in %_ if the row is a hashref. In this case %_ is writable and will change the original row. So e.g. with</p>  <pre>  my $aoh = csv (
      in      =&gt; \&quot;foo\n1\n2\n&quot;,
      headers =&gt; &quot;auto&quot;,
      on_in   =&gt; sub { $_{bar} = 2; },
      );
    </pre> <p>$aoh will be:</p>  <pre>  [ { foo =&gt; 1,
      bar =&gt; 2,
      }
    { foo =&gt; 2,
      bar =&gt; 2,
      }
    ]
    </pre> </dd> 
<dt>on_error</dt> 
<dd>This callback acts exactly as the &quot;error&quot; hook.  <pre>  my @err;
  my $aoa = csv (in =&gt; $fh, on_error =&gt; sub { @err = @_ });
    </pre> <p>is identical to</p>  <pre>  my $aoa = csv (in =&gt; $fh, callbacks =&gt; {
      error =&gt; sub { @err = @_ },
      });
    </pre> <p>It can be used for ignoring errors as well as for just keeping the error in case of analysis after the &quot;csv ()&quot; function has returned.</p>  <pre> my @err;
 my $aoa = csv (in =&gt; &quot;bad.csv, on_error =&gt; sub { @err = @_ });
 die Text::CSV_XS-&gt;error_diag if @err or !$aoa;
    </pre> </dd>
</dl> <h2>INTERNALS</h2>
<dl> 
<dt>Combine (...)</dt> 
 
<dt>Parse (...)</dt> 

</dl>
<p>The arguments to these internal functions are deliberately not described or documented in order to enable the module authors make changes it when they feel the need for it. Using them is highly discouraged as the API may change in future releases.</p> <h2>EXAMPLES</h2> <h3>Reading a CSV file line by line:</h3>
<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 open my $fh, &quot;&lt;&quot;, &quot;file.csv&quot; or die &quot;file.csv: $!&quot;;
 while (my $row = $csv-&gt;getline ($fh)) {
     # do something with @$row
     }
 close $fh or die &quot;file.csv: $!&quot;;
</pre>
<p>or</p>

<pre> my $aoa = csv (in =&gt; &quot;file.csv&quot;, on_in =&gt; sub {
     # do something with %_
     });
</pre>
<p><i>Reading only a single column</i></p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 open my $fh, &quot;&lt;&quot;, &quot;file.csv&quot; or die &quot;file.csv: $!&quot;;
 # get only the 4th column
 my @column = map { $_-&gt;[3] } @{$csv-&gt;getline_all ($fh)};
 close $fh or die &quot;file.csv: $!&quot;;
</pre>
<p>with &quot;csv&quot;, you could do</p>

<pre> my @column = map { $_-&gt;[0] }
     @{csv (in =&gt; &quot;file.csv&quot;, fragment =&gt; &quot;col=4&quot;)};
</pre> <h3>Parsing CSV strings:</h3>
<pre> my $csv = Text::CSV_XS-&gt;new ({ keep_meta_info =&gt; 1, binary =&gt; 1 });
 my $sample_input_string =
     qq{&quot;I said, &quot;&quot;Hi!&quot;&quot;&quot;,Yes,&quot;&quot;,2.34,,&quot;1.09&quot;,&quot;\x{20ac}&quot;,};
 if ($csv-&gt;parse ($sample_input_string)) {
     my @field = $csv-&gt;fields;
     foreach my $col (0 .. $#field) {
         my $quo = $csv-&gt;is_quoted ($col) ? $csv-&gt;{quote_char} : &quot;&quot;;
         printf &quot;%2d: %s%s%s\n&quot;, $col, $quo, $field[$col], $quo;
         }
     }
 else {
     print STDERR &quot;parse () failed on argument: &quot;,
         $csv-&gt;error_input, &quot;\n&quot;;
     $csv-&gt;error_diag ();
     }
</pre>
<p><i>Parsing CSV from memory</i></p>
<p>Given a complete CSV data-set in scalar $data, generate a list of lists to represent the rows and fields</p>

<pre> # The data
 my $data = join &quot;\r\n&quot; =&gt; map { join &quot;,&quot; =&gt; 0 .. 5 } 0 .. 5;
 # in a loop
 my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1 });
 open my $fh, &quot;&lt;&quot;, \$data;
 my @foo;
 while (my $row = $csv-&gt;getline ($fh)) {
     push @foo, $row;
     }
 close $fh;
 # a single call
 my $foo = csv (in =&gt; \$data);
</pre> <h3>Printing CSV data</h3>
<p><i>The fast way: using &quot;print&quot;</i></p>
<p>An example for creating &quot;CSV&quot; files using the &quot;print&quot; method:</p>

<pre> my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, eol =&gt; $/ });
 open my $fh, &quot;&gt;&quot;, &quot;foo.csv&quot; or die &quot;foo.csv: $!&quot;;
 for (1 .. 10) {
     $csv-&gt;print ($fh, [ $_, &quot;$_&quot; ]) or $csv-&gt;error_diag;
     }
 close $fh or die &quot;$tbl.csv: $!&quot;;
</pre>
<p><i>The slow way: using &quot;combine&quot; and &quot;string&quot;</i></p>
<p>or using the slower &quot;combine&quot; and &quot;string&quot; methods:</p>

<pre> my $csv = Text::CSV_XS-&gt;new;
 open my $csv_fh, &quot;&gt;&quot;, &quot;hello.csv&quot; or die &quot;hello.csv: $!&quot;;
 my @sample_input_fields = (
     'You said, &quot;Hello!&quot;',   5.67,
     '&quot;Surely&quot;',   '',   '3.14159');
 if ($csv-&gt;combine (@sample_input_fields)) {
     print $csv_fh $csv-&gt;string, &quot;\n&quot;;
     }
 else {
     print &quot;combine () failed on argument: &quot;,
         $csv-&gt;error_input, &quot;\n&quot;;
     }
 close $csv_fh or die &quot;hello.csv: $!&quot;;
</pre>
<p><i>Generating CSV into memory</i></p>
<p>Format a data-set (@foo) into a scalar value in memory ($data):</p>

<pre> # The data
 my @foo = map { [ 0 .. 5 ] } 0 .. 3;
 # in a loop
 my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, auto_diag =&gt; 1, eol =&gt; &quot;\r\n&quot; });
 open my $fh, &quot;&gt;&quot;, \my $data;
 $csv-&gt;print ($fh, $_) for @foo;
 close $fh;
 # a single call
 csv (in =&gt; \@foo, out =&gt; \my $data);
</pre> <h3>Rewriting CSV</h3>
<p><i>Changing separator</i></p>
<p>Rewrite &quot;CSV&quot; files with &quot;;&quot; as separator character to well-formed &quot;CSV&quot;:</p>

<pre> use Text::CSV_XS qw( csv );
 csv (in =&gt; csv (in =&gt; &quot;bad.csv&quot;, sep_char =&gt; &quot;;&quot;), out =&gt; *STDOUT);
</pre>
<p>As &quot;STDOUT&quot; is now default in &quot;csv&quot;, a one-liner converting a UTF-16 CSV file with BOM and TAB-separation to valid UTF-8 CSV could be:</p>

<pre> $ perl -C3 -MText::CSV_XS=csv -we\
    'csv(in=&gt;&quot;utf16tab.csv&quot;,encoding=&gt;&quot;utf16&quot;,sep=&gt;&quot;\t&quot;)' &gt;utf8.csv
</pre>
<p><i>Unifying EOL</i></p>
<p>Rewrite a CSV file with mixed EOL and/or inconsistent quotation into a new CSV file with consistent EOL and quotation. Attributes apply.</p>

<pre> use Text::CSV_XS qw( csv );
 csv (in =&gt; &quot;file.csv&quot;, out =&gt; &quot;newfile.csv&quot;, quote_space =&gt; 1);
</pre> <h3>Dumping database tables to CSV</h3>
<p>Dumping a database table can be simple as this (TIMTOWTDI):</p>

<pre> my $dbh = DBI-&gt;connect (...);
 my $sql = &quot;select * from foo&quot;;
 # using your own loop
 open my $fh, &quot;&gt;&quot;, &quot;foo.csv&quot; or die &quot;foo.csv: $!\n&quot;;
 my $csv = Text::CSV_XS-&gt;new ({ binary =&gt; 1, eol =&gt; &quot;\r\n&quot; });
 my $sth = $dbh-&gt;prepare ($sql); $sth-&gt;execute;
 $csv-&gt;print ($fh, $sth-&gt;{NAME_lc});
 while (my $row = $sth-&gt;fetch) {
     $csv-&gt;print ($fh, $row);
     }
 # using the csv function, all in memory
 csv (out =&gt; &quot;foo.csv&quot;, in =&gt; $dbh-&gt;selectall_arrayref ($sql));
 # using the csv function, streaming with callbacks
 my $sth = $dbh-&gt;prepare ($sql); $sth-&gt;execute;
 csv (out =&gt; &quot;foo.csv&quot;, in =&gt; sub { $sth-&gt;fetch            });
 csv (out =&gt; &quot;foo.csv&quot;, in =&gt; sub { $sth-&gt;fetchrow_hashref });
</pre>
<p>Note that this does not discriminate between &quot;empty&quot; values and NULL-values from the database, as both will be the same empty field in CSV. To enable distinction between the two, use &quot;quote_empty&quot;.</p>

<pre> csv (out =&gt; &quot;foo.csv&quot;, in =&gt; sub { $sth-&gt;fetch }, quote_empty =&gt; 1);
</pre>
<p>If the database import utility supports special sequences to insert &quot;NULL&quot; values into the database, like MySQL/MariaDB supports &quot;\N&quot;, use a filter or a map</p>

<pre> csv (out =&gt; &quot;foo.csv&quot;, in =&gt; sub { $sth-&gt;fetch },
                     on_in =&gt; sub { $_ //= &quot;\\N&quot; for @{$_[1]} });
 while (my $row = $sth-&gt;fetch) {
     $csv-&gt;print ($fh, [ map { $_ // &quot;\\N&quot; } @$row ]);
     }
</pre>
<p>Note that this will not work as expected when choosing the backslash (&quot;\&quot;) as &quot;escape_char&quot;, as that will cause the &quot;\&quot; to need to be escaped by yet another &quot;\&quot;, which will cause the field to need quotation and thus ending up as &quot;\\N&quot; instead of &quot;\N&quot;. See also &quot;undef_str&quot;.</p>

<pre> csv (out =&gt; &quot;foo.csv&quot;, in =&gt; sub { $sth-&gt;fetch }, undef_str =&gt; &quot;\\N&quot;);
</pre>
<p>These special sequences are not recognized by Text::CSV_XS on parsing the CSV generated like this, but map and filter are your friends again</p>

<pre> while (my $row = $csv-&gt;getline ($fh)) {
     $sth-&gt;execute (map { $_ eq &quot;\\N&quot; ? undef : $_ } @$row);
     }
 csv (in =&gt; &quot;foo.csv&quot;, filter =&gt; { 1 =&gt; sub {
     $sth-&gt;execute (map { $_ eq &quot;\\N&quot; ? undef : $_ } @{$_[1]}); 0; }});
</pre> <h3>Converting CSV to JSON</h3>
<pre> use Text::CSV_XS qw( csv );
 use JSON; # or Cpanel::JSON::XS for better performance
 # AoA (no header interpretation)
 say encode_json (csv (in =&gt; &quot;file.csv&quot;));
 # AoH (convert to structures)
 say encode_json (csv (in =&gt; &quot;file.csv&quot;, bom =&gt; 1));
</pre>
<p>Yes, it is that simple.</p> <h3>The examples folder</h3>
<p>For more extended examples, see the <i>examples/</i> 1. sub-directory in the original distribution or the git repository 2.</p>

<pre> 1. https://github.com/Tux/Text-CSV_XS/tree/master/examples
 2. https://github.com/Tux/Text-CSV_XS
</pre>
<p>The following files can be found there:</p>
<dl> 
<dt>parser-xs.pl</dt> 
<dd>This can be used as a boilerplate to parse invalid &quot;CSV&quot; and parse beyond (expected) errors alternative to using the &quot;error&quot; callback.  <pre> $ perl examples/parser-xs.pl bad.csv &gt;good.csv
    </pre> </dd> 
<dt>csv-check</dt> 
<dd>This is a command-line tool that uses parser-xs.pl techniques to check the &quot;CSV&quot; file and report on its content.  <pre> $ csv-check files/utf8.csv
 Checked files/utf8.csv  with csv-check 1.9
 using Text::CSV_XS 1.32 with perl 5.26.0 and Unicode 9.0.0
 OK: rows: 1, columns: 2
     sep = &lt;,&gt;, quo = &lt;&quot;&gt;, bin = &lt;1&gt;, eol = &lt;&quot;\n&quot;&gt;
    </pre> </dd> 
<dt>csv-split</dt> 
<dd>This command splits &quot;CSV&quot; files into smaller files, keeping (part of) the header. Options include maximum number of (data) rows per file and maximum number of columns per file or a combination of the two.</dd> 
<dt>csv2xls</dt> 
<dd>A script to convert &quot;CSV&quot; to Microsoft Excel (&quot;XLS&quot;). This requires extra modules Date::Calc and Spreadsheet::WriteExcel. The converter accepts various options and can produce UTF-8 compliant Excel files.</dd> 
<dt>csv2xlsx</dt> 
<dd>A script to convert &quot;CSV&quot; to Microsoft Excel (&quot;XLSX&quot;). This requires the modules Date::Calc and Spreadsheet::Writer::XLSX. The converter does accept various options including merging several &quot;CSV&quot; files into a single Excel file.</dd> 
<dt>csvdiff</dt> 
<dd>A script that provides colorized diff on sorted CSV files, assuming first line is header and first field is the key. Output options include colorized ANSI escape codes or HTML.  <pre> $ csvdiff --html --output=diff.html file1.csv file2.csv
    </pre> </dd> 
<dt>rewrite.pl</dt> 
<dd>A script to rewrite (in)valid CSV into valid CSV files. Script has options to generate confusing CSV files or CSV files that conform to Dutch MS-Excel exports (using &quot;;&quot; as separation). <p>Script - by default - honors BOM and auto-detects separation converting it to default standard CSV with &quot;,&quot; as separator.</p> </dd>
</dl> <h2>CAVEATS</h2>
<p>Text::CSV_XS is <i>not</i> designed to detect the characters used to quote and separate fields. The parsing is done using predefined (default) settings. In the examples sub-directory, you can find scripts that demonstrate how you could try to detect these characters yourself.</p> <h3>Microsoft Excel</h3>
<p>The import/export from Microsoft Excel is a <i>risky task</i>, according to the documentation in &quot;Text::CSV::Separator&quot;. Microsoft uses the system's list separator defined in the regional settings, which happens to be a semicolon for Dutch, German and Spanish (and probably some others as well). For the English locale, the default is a comma. In Windows however, the user is free to choose a predefined locale, and then change <i>every</i> individual setting in it, so checking the locale is no solution.</p>
<p>As of version 1.17, a lone first line with just</p>

<pre>  sep=;
</pre>
<p>will be recognized and honored when parsing with &quot;getline&quot;.</p> <h2>TODO</h2>
<dl> 
<dt>More Errors &amp; Warnings</dt> 
<dd>New extensions ought to be clear and concise in reporting what error has occurred where and why, and maybe also offer a remedy to the problem. <p>&quot;error_diag&quot; is a (very) good start, but there is more work to be done in this area.</p> <p>Basic calls should croak or warn on illegal parameters. Errors should be documented.</p> </dd> 
<dt>setting meta info</dt> 
<dd>Future extensions might include extending the &quot;meta_info&quot;, &quot;is_quoted&quot;, and &quot;is_binary&quot; to accept setting these flags for fields, so you can specify which fields are quoted in the &quot;combine&quot;/&quot;string&quot; combination.  <pre> $csv-&gt;meta_info (0, 1, 1, 3, 0, 0);
 $csv-&gt;is_quoted (3, 1);
    </pre> <p>Metadata Vocabulary for Tabular Data &lt;http://w3c.github.io/csvw/metadata/&gt; (a W3C editor's draft) could be an example for supporting more metadata.</p> </dd> 
<dt>Parse the whole file at once</dt> 
<dd>Implement new methods or functions that enable parsing of a complete file at once, returning a list of hashes. Possible extension to this could be to enable a column selection on the call:  <pre> my @AoH = $csv-&gt;parse_file ($filename, { cols =&gt; [ 1, 4..8, 12 ]});
    </pre> <p>returning something like</p>  <pre> [ { fields =&gt; [ 1, 2, &quot;foo&quot;, 4.5, undef, &quot;&quot;, 8 ],
     flags  =&gt; [ ... ],
     },
   { fields =&gt; [ ... ],
     .
     },
   ]
    </pre> <p>Note that the &quot;csv&quot; function already supports most of this, but does not return flags. &quot;getline_all&quot; returns all rows for an open stream, but this will not return flags either. &quot;fragment&quot; can reduce the required rows <i>or</i> columns, but cannot combine them.</p> </dd> 
<dt>provider</dt> 
<dd> <pre> csv (in =&gt; $fh) vs csv (provider =&gt; sub { get_line });
    </pre> <p>Whatever the attribute name might end up to be, this should make it easier to add input providers for parsing. Currently most special variations for the &quot;in&quot; attribute are aimed at CSV generation: e.g. a callback is defined to return a reference to a record. This new attribute should enable passing data to parse, like getline.</p> <p>Suggested by Johan Vromans.</p> </dd> 
<dt>Cookbook</dt> 
<dd>Write a document that has recipes for most known non-standard (and maybe some standard) &quot;CSV&quot; formats, including formats that use &quot;TAB&quot;, &quot;;&quot;, &quot;|&quot;, or other non-comma separators. <p>Examples could be taken from W3C's CSV on the Web: Use Cases and Requirements &lt;http://w3c.github.io/csvw/use-cases-and-requirements/index.html&gt;</p> </dd> 
<dt>Steal</dt> 
<dd>Steal good new ideas and features from PapaParse &lt;http://papaparse.com&gt; or csvkit &lt;http://csvkit.readthedocs.org&gt;.</dd> 
<dt>Raku support</dt> 
<dd>Raku support can be found here &lt;https://github.com/Tux/CSV&gt;. The interface is richer in support than the Perl5 API, as Raku supports more types. <p>The Raku version does not (yet) support pure binary CSV datasets.</p> </dd>
</dl> <h3>NOT TODO</h3>
<dl> 
<dt>combined methods</dt> 
<dd>Requests for adding means (methods) that combine &quot;combine&quot; and &quot;string&quot; in a single call will <b>not</b> be honored (use &quot;print&quot; instead). Likewise for &quot;parse&quot; and &quot;fields&quot; (use &quot;getline&quot; instead), given the problems with embedded newlines.</dd>
</dl> <h3>Release plan</h3>
<p>No guarantees, but this is what I had in mind some time ago:</p>
<dl> 
<dt>•</dt> 
<dd>DIAGNOSTICS section in pod to *describe* the errors (see below)</dd>
</dl> <h2>EBCDIC</h2>
<p>Everything should now work on native EBCDIC systems. As the test does not cover all possible codepoints and Encode does not support &quot;utf-ebcdic&quot;, there is no guarantee that all handling of Unicode is done correct.</p>
<p>Opening &quot;EBCDIC&quot; encoded files on &quot;ASCII&quot;+ systems is likely to succeed using Encode's &quot;cp37&quot;, &quot;cp1047&quot;, or &quot;posix-bc&quot;:</p>

<pre> open my $fh, &quot;&lt;:encoding(cp1047)&quot;, &quot;ebcdic_file.csv&quot; or die &quot;...&quot;;
</pre> <h2>DIAGNOSTICS</h2>
<p>Still under construction ...</p>
<p>If an error occurs, &quot;$csv-&gt;error_diag&quot; can be used to get information on the cause of the failure. Note that for speed reasons the internal value is never cleared on success, so using the value returned by &quot;error_diag&quot; in normal cases - when no error occurred - may cause unexpected results.</p>
<p>If the constructor failed, the cause can be found using &quot;error_diag&quot; as a class method, like &quot;Text::CSV_XS-&gt;error_diag&quot;.</p>
<p>The &quot;$csv-&gt;error_diag&quot; method is automatically invoked upon error when the contractor was called with &quot;auto_diag&quot; set to 1 or 2, or when autodie is in effect. When set to 1, this will cause a &quot;warn&quot; with the error message, when set to 2, it will &quot;die&quot;. &quot;2012 - EOF&quot; is excluded from &quot;auto_diag&quot; reports.</p>
<p>Errors can be (individually) caught using the &quot;error&quot; callback.</p>
<p>The errors as described below are available. I have tried to make the error itself explanatory enough, but more descriptions will be added. For most of these errors, the first three capitals describe the error category:</p>
<ul> <li>INI <p>Initialization error or option conflict.</p> </li> <li>ECR <p>Carriage-Return related parse error.</p> </li> <li>EOF <p>End-Of-File related parse error.</p> </li> <li>EIQ <p>Parse error inside quotation.</p> </li> <li>EIF <p>Parse error inside field.</p> </li> <li>ECB <p>Combine error.</p> </li> <li>EHR <p>HashRef parse related error.</p> </li>
</ul>
<p>And below should be the complete list of error codes that can be returned:</p>
<ul> <li>1001 &quot;INI - sep_char is equal to quote_char or escape_char&quot; <p>The separation character cannot be equal to the quotation character or to the escape character, as this would invalidate all parsing rules.</p> </li> <li>1002 &quot;INI - allow_whitespace with escape_char or quote_char SP or TAB&quot; <p>Using the &quot;allow_whitespace&quot; attribute when either &quot;quote_char&quot; or &quot;escape_char&quot; is equal to &quot;SPACE&quot; or &quot;TAB&quot; is too ambiguous to allow.</p> </li> <li>1003 &quot;INI - \r or \n in main attr not allowed&quot; <p>Using default &quot;eol&quot; characters in either &quot;sep_char&quot;, &quot;quote_char&quot;, or &quot;escape_char&quot; is not allowed.</p> </li> <li>1004 &quot;INI - callbacks should be undef or a hashref&quot; <p>The &quot;callbacks&quot; attribute only allows one to be &quot;undef&quot; or a hash reference.</p> </li> <li>1005 &quot;INI - EOL too long&quot; <p>The value passed for EOL is exceeding its maximum length (16).</p> </li> <li>1006 &quot;INI - SEP too long&quot; <p>The value passed for SEP is exceeding its maximum length (16).</p> </li> <li>1007 &quot;INI - QUOTE too long&quot; <p>The value passed for QUOTE is exceeding its maximum length (16).</p> </li> <li>1008 &quot;INI - SEP undefined&quot; <p>The value passed for SEP should be defined and not empty.</p> </li> <li>1010 &quot;INI - the header is empty&quot; <p>The header line parsed in the &quot;header&quot; is empty.</p> </li> <li>1011 &quot;INI - the header contains more than one valid separator&quot; <p>The header line parsed in the &quot;header&quot; contains more than one (unique) separator character out of the allowed set of separators.</p> </li> <li>1012 &quot;INI - the header contains an empty field&quot; <p>The header line parsed in the &quot;header&quot; contains an empty field.</p> </li> <li>1013 &quot;INI - the header contains non-unique fields&quot; <p>The header line parsed in the &quot;header&quot; contains at least two identical fields.</p> </li> <li>1014 &quot;INI - header called on undefined stream&quot; <p>The header line cannot be parsed from an undefined source.</p> </li> <li>1500 &quot;PRM - Invalid/unsupported argument(s)&quot; <p>Function or method called with invalid argument(s) or parameter(s).</p> </li> <li>1501 &quot;PRM - The key attribute is passed as an unsupported type&quot; <p>The &quot;key&quot; attribute is of an unsupported type.</p> </li> <li>1502 &quot;PRM - The value attribute is passed without the key attribute&quot; <p>The &quot;value&quot; attribute is only allowed when a valid key is given.</p> </li> <li>1503 &quot;PRM - The value attribute is passed as an unsupported type&quot; <p>The &quot;value&quot; attribute is of an unsupported type.</p> </li> <li>2010 &quot;ECR - QUO char inside quotes followed by CR not part of EOL&quot; <p>When &quot;eol&quot; has been set to anything but the default, like &quot;\r\t\n&quot;, and the &quot;\r&quot; is following the <b>second</b> (closing) &quot;quote_char&quot;, where the characters following the &quot;\r&quot; do not make up the &quot;eol&quot; sequence, this is an error.</p> </li> <li>2011 &quot;ECR - Characters after end of quoted field&quot; <p>Sequences like &quot;1,foo,&quot;bar&quot;baz,22,1&quot; are not allowed. &quot;bar&quot; is a quoted field and after the closing double-quote, there should be either a new-line sequence or a separation character.</p> </li> <li>2012 &quot;EOF - End of data in parsing input stream&quot; <p>Self-explaining. End-of-file while inside parsing a stream. Can happen only when reading from streams with &quot;getline&quot;, as using &quot;parse&quot; is done on strings that are not required to have a trailing &quot;eol&quot;.</p> </li> <li>2013 &quot;INI - Specification error for fragments RFC7111&quot; <p>Invalid specification for URI &quot;fragment&quot; specification.</p> </li> <li>2014 &quot;ENF - Inconsistent number of fields&quot; <p>Inconsistent number of fields under strict parsing.</p> </li> <li>2015 &quot;ERW - Empty row&quot; <p>An empty row was not allowed.</p> </li> <li>2016 &quot;EOL - Inconsistent EOL&quot; <p>Inconsistent End-Of-Line detected under strict_eol parsing.</p> </li> <li>2021 &quot;EIQ - NL char inside quotes, binary off&quot; <p>Sequences like &quot;1,&quot;foo\nbar&quot;,22,1&quot; are allowed only when the binary option has been selected with the constructor.</p> </li> <li>2022 &quot;EIQ - CR char inside quotes, binary off&quot; <p>Sequences like &quot;1,&quot;foo\rbar&quot;,22,1&quot; are allowed only when the binary option has been selected with the constructor.</p> </li> <li>2023 &quot;EIQ - QUO character not allowed&quot; <p>Sequences like &quot;&quot;foo &quot;bar&quot; baz&quot;,qu&quot; and &quot;2023,&quot;,2008-04-05,&quot;Foo, Bar&quot;,\n&quot; will cause this error.</p> </li> <li>2024 &quot;EIQ - EOF cannot be escaped, not even inside quotes&quot; <p>The escape character is not allowed as last character in an input stream.</p> </li> <li>2025 &quot;EIQ - Loose unescaped escape&quot; <p>An escape character should escape only characters that need escaping.</p> <p>Allowing the escape for other characters is possible with the attribute &quot;allow_loose_escapes&quot;.</p> </li> <li>2026 &quot;EIQ - Binary character inside quoted field, binary off&quot; <p>Binary characters are not allowed by default. Exceptions are fields that contain valid UTF-8, that will automatically be upgraded if the content is valid UTF-8. Set &quot;binary&quot; to 1 to accept binary data.</p> </li> <li>2027 &quot;EIQ - Quoted field not terminated&quot; <p>When parsing a field that started with a quotation character, the field is expected to be closed with a quotation character. When the parsed line is exhausted before the quote is found, that field is not terminated.</p> </li> <li>2030 &quot;EIF - NL char inside unquoted verbatim, binary off&quot;</li> <li>2031 &quot;EIF - CR char is first char of field, not part of EOL&quot;</li> <li>2032 &quot;EIF - CR char inside unquoted, not part of EOL&quot;</li> <li>2034 &quot;EIF - Loose unescaped quote&quot;</li> <li>2035 &quot;EIF - Escaped EOF in unquoted field&quot;</li> <li>2036 &quot;EIF - ESC error&quot;</li> <li>2037 &quot;EIF - Binary character in unquoted field, binary off&quot;</li> <li>2110 &quot;ECB - Binary character in Combine, binary off&quot;</li> <li>2200 &quot;EIO - print to IO failed. See errno&quot;</li> <li>3001 &quot;EHR - Unsupported syntax for column_names ()&quot;</li> <li>3002 &quot;EHR - getline_hr () called before column_names ()&quot;</li> <li>3003 &quot;EHR - bind_columns () and column_names () fields count mismatch&quot;</li> <li>3004 &quot;EHR - bind_columns () only accepts refs to scalars&quot;</li> <li>3006 &quot;EHR - bind_columns () did not pass enough refs for parsed fields&quot;</li> <li>3007 &quot;EHR - bind_columns needs refs to writable scalars&quot;</li> <li>3008 &quot;EHR - unexpected error in bound fields&quot;</li> <li>3009 &quot;EHR - print_hr () called before column_names ()&quot;</li> <li>3010 &quot;EHR - print_hr () called with invalid arguments&quot;</li>
</ul> <h2>SEE ALSO</h2>
<p>IO::File, IO::Handle, IO::Wrap, Text::CSV, Text::CSV_PP, Text::CSV::Encoded, Text::CSV::Separator, Text::CSV::Slurp, Spreadsheet::CSV and Spreadsheet::Read, and of course perl.</p>
<p>If you are using Raku, have a look at &quot;Text::CSV&quot; in the Raku ecosystem, offering the same features.</p>
<p>A beautiful Love Letter &lt;https://github.com/medialab/xan/blob/master/docs/LOVE_LETTER.md&gt; to &quot;CSV&quot; by the developers of xan &lt;https://github.com/medialab/xan#readme&gt;.</p>
<p><i>non-perl</i></p>
<p>A CSV parser in JavaScript, also used by W3C &lt;http://www.w3.org&gt;, is the multi-threaded in-browser PapaParse &lt;http://papaparse.com/&gt;.</p>
<p>csvkit &lt;http://csvkit.readthedocs.org&gt; is a python CSV parsing toolkit.</p> <h2>AUTHOR</h2>
<p>Alan Citterman <i>&lt;alan@mfgrtl.com&gt;</i> wrote the original Perl module. Please don't send mail concerning Text::CSV_XS to Alan, who is not involved in the C/XS part that is now the main part of the module.</p>
<p>Jochen Wiedmann <i>&lt;joe@ispsoft.de&gt;</i> rewrote the en- and decoding in C by implementing a simple finite-state machine. He added variable quote, escape and separator characters, the binary mode and the print and getline methods. See <i>ChangeLog</i> releases 0.10 through 0.23.</p>
<p>H.Merijn Brand <i>&lt;hmbrand@cpan.org&gt;</i> cleaned up the code, added the field flags methods, wrote the major part of the test suite, completed the documentation, fixed most RT bugs, added all the allow flags and the &quot;csv&quot; function. See ChangeLog releases 0.25 and on.</p> <h2>COPYRIGHT AND LICENSE</h2>
<pre> Copyright (C) 2007-2026 H.Merijn Brand.  All rights reserved.
 Copyright (C) 1998-2001 Jochen Wiedmann. All rights reserved.
 Copyright (C) 1997      Alan Citterman.  All rights reserved.
</pre>
<p>This library is free software; you can redistribute and/or modify it under the same terms as Perl itself.</p>
