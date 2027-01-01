---
title: "Regexp::Common::number(3)"
name: "regexp-common-number"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-number/"
description: "Regexp::Common::number – provide regexes for numbers"
---

<p>Regexp::Common::number -- provide regexes for numbers</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /number/;
    while (&lt;&gt;) {
        /^$RE{num}{int}$/                and  print "Integer\n";
        /^$RE{num}{real}$/               and  print "Real\n";
        /^$RE{num}{real}{-base =&gt; 16}$/  and  print "Hexadecimal real\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{num}{int}{-base}{-sep}{-group}{-places}{-sign}&quot;</h3>
<p>Returns a pattern that matches an integer.</p>
<p>If &quot;-base =&gt; <i>B</i>&quot; is specified, the integer is in base <i>B</i>, with &quot;2 &lt;= <i>B</i> &lt;= 36&quot;. For bases larger than 10, upper case letters are used. The default base is 10.</p>
<p>If &quot;-sep =&gt; <i>P</i>&quot; is specified, the pattern <i>P</i> is required as a grouping marker within the number. If this option is not given, no grouping marker is used.</p>
<p>If &quot;-group =&gt; <i>N</i>&quot; is specified, digits between grouping markers must be grouped in sequences of exactly <i>N</i> digits. The default value of <i>N</i> is 3. If &quot;-group =&gt; <i>N,M</i>&quot; is specified, digits between grouping markers must be grouped in sequences of at least <i>N</i> digits, and at most <i>M</i> digits. This option is ignored unless the &quot;-sep&quot; option is used.</p>
<p>If &quot;-places =&gt; <i>N</i>&quot; is specified, the integer recognized must be exactly <i>N</i> digits wide. If &quot;-places =&gt; <i>N,M</i>&quot; is specified, the integer must be at least <i>N</i> wide, and at most <i>M</i> characters. There is no default, which means that integers are unlimited in size. This option is ignored if the &quot;-sep&quot; option is used.</p>
<p>If &quot;-sign =&gt; <i>P</i>&quot; is used, it's a pattern the leading sign has to match. This defaults to &quot;[-+]?&quot;, which means the number is optionally preceded by a minus or a plus. If you want to match unsigned integers, use &quot;$RE{num}{int}{-sign =&gt; ''}&quot;.</p>
<p>For example:</p>

<pre> $RE{num}{int}                          # match 1234567
 $RE{num}{int}{-sep=&gt;','}               # match 1,234,567
 $RE{num}{int}{-sep=&gt;',?'}              # match 1234567 or 1,234,567
 $RE{num}{int}{-sep=&gt;'.'}{-group=&gt;4}    # match 1.2345.6789
</pre>
<p>Under &quot;-keep&quot; (see Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire number</dd> 
<dt>$2</dt> 
<dd>captures the optional sign of the number</dd> 
<dt>$3</dt> 
<dd>captures the complete set of digits</dd>
</dl> <h3>&quot;$RE{num}{real}{-base}{-radix}{-places}{-sep}{-group}{-expon}&quot;</h3>
<p>Returns a pattern that matches a floating-point number.</p>
<p>If &quot;-base=<i>N</i>&quot; is specified, the number is assumed to be in that base (with A..Z representing the digits for 11..36). By default, the base is 10.</p>
<p>If &quot;-radix=<i>P</i>&quot; is specified, the pattern <i>P</i> is used as the radix point for the number (i.e. the &quot;decimal point&quot; in base 10). The default is &quot;qr/[.]/&quot;.</p>
<p>If &quot;-places=<i>N</i>&quot; is specified, the number is assumed to have exactly <i>N</i> places after the radix point. If &quot;-places=<i>M,N</i>&quot; is specified, the number is assumed to have between <i>M</i> and <i>N</i> places after the radix point. By default, the number of places is unrestricted.</p>
<p>If &quot;-sep=<i>P</i>&quot; specified, the pattern <i>P</i> is required as a grouping marker within the pre-radix section of the number. By default, no separator is allowed.</p>
<p>If &quot;-group=<i>N</i>&quot; is specified, digits between grouping separators must be grouped in sequences of exactly <i>N</i> characters. The default value of <i>N</i> is 3.</p>
<p>If &quot;-expon=<i>P</i>&quot; is specified, the pattern <i>P</i> is used as the exponential marker. The default value of <i>P</i> is &quot;qr/[Ee]/&quot;.</p>
<p>If &quot;-sign=<i>P</i>&quot; is specified, the pattern <i>P</i> is used to match the leading sign (and the sign of the exponent). This defaults to &quot;[-+]?&quot;, means means that an optional plus or minus sign can be used.</p>
<p>For example:</p>

<pre> $RE{num}{real}                  # matches 123.456 or -0.1234567
 $RE{num}{real}{-places=&gt;2}      # matches 123.45 or -0.12
 $RE{num}{real}{-places=&gt;'0,3'}  # matches 123.456 or 0 or 9.8
 $RE{num}{real}{-sep=&gt;'[,.]?'}   # matches 123,456 or 123.456
 $RE{num}{real}{-base=&gt;3'}       # matches 121.102
</pre>
<p>Under &quot;-keep&quot;:</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire match</dd> 
<dt>$2</dt> 
<dd>captures the optional sign of the number</dd> 
<dt>$3</dt> 
<dd>captures the complete mantissa</dd> 
<dt>$4</dt> 
<dd>captures the whole number portion of the mantissa</dd> 
<dt>$5</dt> 
<dd>captures the radix point</dd> 
<dt>$6</dt> 
<dd>captures the fractional portion of the mantissa</dd> 
<dt>$7</dt> 
<dd>captures the optional exponent marker</dd> 
<dt>$8</dt> 
<dd>captures the entire exponent value</dd> 
<dt>$9</dt> 
<dd>captures the optional sign of the exponent</dd> 
<dt>$10</dt> 
<dd>captures the digits of the exponent</dd>
</dl> <h3>&quot;$RE{num}{dec}{-radix}{-places}{-sep}{-group}{-expon}&quot;</h3>
<p>A synonym for &quot;$RE{num}{real}{-base=&gt;10}{...}&quot;</p> <h3>&quot;$RE{num}{oct}{-radix}{-places}{-sep}{-group}{-expon}&quot;</h3>
<p>A synonym for &quot;$RE{num}{real}{-base=&gt;8}{...}&quot;</p> <h3>&quot;$RE{num}{bin}{-radix}{-places}{-sep}{-group}{-expon}&quot;</h3>
<p>A synonym for &quot;$RE{num}{real}{-base=&gt;2}{...}&quot;</p> <h3>&quot;$RE{num}{hex}{-radix}{-places}{-sep}{-group}{-expon}&quot;</h3>
<p>A synonym for &quot;$RE{num}{real}{-base=&gt;16}{...}&quot;</p> <h3>&quot;$RE{num}{decimal}{-base}{-radix}{-places}{-sep}{-group}&quot;</h3>
<p>The same as &quot;$RE{num}{real}&quot;, except that an exponent isn't allowed. Hence, this returns a pattern matching <i>decimal</i> numbers.</p>
<p>If &quot;-base=<i>N</i>&quot; is specified, the number is assumed to be in that base (with A..Z representing the digits for 11..36). By default, the base is 10.</p>
<p>If &quot;-radix=<i>P</i>&quot; is specified, the pattern <i>P</i> is used as the radix point for the number (i.e. the &quot;decimal point&quot; in base 10). The default is &quot;qr/[.]/&quot;.</p>
<p>If &quot;-places=<i>N</i>&quot; is specified, the number is assumed to have exactly <i>N</i> places after the radix point. If &quot;-places=<i>M,N</i>&quot; is specified, the number is assumed to have between <i>M</i> and <i>N</i> places after the radix point. By default, the number of places is unrestricted.</p>
<p>If &quot;-sep=<i>P</i>&quot; specified, the pattern <i>P</i> is required as a grouping marker within the pre-radix section of the number. By default, no separator is allowed.</p>
<p>If &quot;-group=<i>N</i>&quot; is specified, digits between grouping separators must be grouped in sequences of exactly <i>N</i> characters. The default value of <i>N</i> is 3.</p>
<p>For example:</p>

<pre> $RE{num}{decimal}                  # matches 123.456 or -0.1234567
 $RE{num}{decimal}{-places=&gt;2}      # matches 123.45 or -0.12
 $RE{num}{decimal}{-places=&gt;'0,3'}  # matches 123.456 or 0 or 9.8
 $RE{num}{decimal}{-sep=&gt;'[,.]?'}   # matches 123,456 or 123.456
 $RE{num}{decimal}{-base=&gt;3'}       # matches 121.102
</pre>
<p>Under &quot;-keep&quot;:</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire match</dd> 
<dt>$2</dt> 
<dd>captures the optional sign of the number</dd> 
<dt>$3</dt> 
<dd>captures the complete mantissa</dd> 
<dt>$4</dt> 
<dd>captures the whole number portion of the mantissa</dd> 
<dt>$5</dt> 
<dd>captures the radix point</dd> 
<dt>$6</dt> 
<dd>captures the fractional portion of the mantissa</dd>
</dl> <h3>&quot;$RE{num}{square}&quot;</h3>
<p>Returns a pattern that matches a (decimal) square. Because Perl's arithmetic is lossy when using integers over about 53 bits, this pattern only recognizes numbers less than 9000000000000000, if one uses a Perl that is configured to use 64 bit integers. Otherwise, the limit is 2147483647. These restrictions were introduced in versions 2.116 and 2.117 of Regexp::Common. Regardless whether &quot;-keep&quot; was set, the matched number will be returned in $1.</p> <h3>&quot;$RE{num}{roman}&quot;</h3>
<p>Returns a pattern that matches an integer written in Roman numbers. Case doesn't matter. There is no unique way of writing Roman numerals, but we will not match anything. We require the Roman numerals to list the symbols in order (largest first). The symbols for thousand (&quot;M&quot;), hundred (&quot;C&quot;), ten (&quot;X&quot;), and one (&quot;I&quot;) can not be repeated more than four times. The symbols for five hundred (&quot;D&quot;), fifty (&quot;L&quot;), and five (&quot;V&quot;) may not appear more than once. A sequence of four repeated characters may also be written as a subtraction: by using the repeated character just once, and have it followed by the symbol which is 5 or 10 as large. So, four can be written as &quot;IIII&quot;, or as &quot;IV&quot;, and nine may be written as &quot;VIIII&quot; or &quot;IX&quot;. This corresponds to most modern uses of Roman numerals.</p>
<p>The largest number which will be matched is 4999, or &quot;MMMMDCCCCLXXXXVIIII&quot;, or &quot;MMMMCMXCIX&quot;.</p>
<p>Under &quot;-keep&quot;, the number will be captured in $1.</p> <h2>SEE ALSO</h2>
<p>Regexp::Common for a general description of how to use this interface.</p> <h2>AUTHOR</h2>
<p>Damian Conway (damian@conway.org)</p> <h2>MAINTENANCE</h2>
<p>This package is maintained by Abigail (<i>regexp-common@abigail.freedom.nl</i>).</p> <h2>BUGS AND IRRITATIONS</h2>
<p>Bound to be plenty.</p>
<p>For a start, there are many common regexes missing. Send them in to <i>regexp-common@abigail.freedom.nl</i>.</p> <h2>LICENSE and COPYRIGHT</h2>
<p>This software is Copyright (c) 2001 - 2024, Damian Conway and Abigail.</p>
<p>This module is free software, and maybe used under any of the following licenses:</p>

<pre> 1) The Perl Artistic License.     See the file COPYRIGHT.AL.
 2) The Perl Artistic License 2.0. See the file COPYRIGHT.AL2.
 3) The BSD License.               See the file COPYRIGHT.BSD.
 4) The MIT License.               See the file COPYRIGHT.MIT.
</pre>
