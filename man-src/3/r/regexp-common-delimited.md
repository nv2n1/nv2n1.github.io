---
title: "Regexp::Common::delimited(3)"
name: "regexp-common-delimited"
section: "3"
letter: "r"
url: "/docs/linux/man/3-regexp-common-delimited/"
description: "Regexp::Common::delimited – provides a regex for delimited strings"
---

<p>Regexp::Common::delimited -- provides a regex for delimited strings</p> <h2>SYNOPSIS</h2>
<pre><code>    use Regexp::Common qw /delimited/;
    while (&lt;&gt;) {
        /$RE{delimited}{-delim=&gt;'"'}/  and print 'a \" delimited string';
        /$RE{delimited}{-delim=&gt;'/'}/  and print 'a \/ delimited string';
    }</code></pre><h2>DESCRIPTION</h2>
<p>Please consult the manual of Regexp::Common for a general description of the works of this interface.</p>
<p>Do not use this module directly, but load it via <i>Regexp::Common</i>.</p> <h3>&quot;$RE{delimited}{-delim}{-cdelim}{-esc}&quot;</h3>
<p>Returns a pattern that matches a single-character-delimited substring, with optional internal escaping of the delimiter.</p>
<p>When &quot;-delim =&quot; <i>S</i>&gt; is specified, each character in the sequence <i>S</i> is a possible delimiter. There is no default delimiter, so this flag must always be specified.</p>
<p>By default, the closing delimiter is the same character as the opening delimiter. If this is not wanted, for instance, if you want to match a string with symmetric delimiters, you can specify the closing delimiter(s) with &quot;-cdelim =&quot; <i>S</i>&gt;. Each character in <i>S</i> is matched with the corresponding character supplied with the &quot;-delim&quot; option. If the &quot;-cdelim&quot; option has less characters than the &quot;-delim&quot; option, the last character is repeated as often as necessary. If the &quot;-cdelim&quot; option has more characters than the &quot;-delim&quot; option, the extra characters are ignored.</p>
<p>If &quot;-esc =&quot; <i>S</i>&gt; is specified, each character in the sequence <i>S</i> is the delimiter for the corresponding character in the &quot;-delim=<i>S</i>&quot; list. The default escape is backslash.</p>
<p>For example:</p>

<pre>   $RE{delimited}{-delim=&gt;'&quot;'}               # match &quot;a \&quot; delimited string&quot;
   $RE{delimited}{-delim=&gt;'&quot;'}{-esc=&gt;'&quot;'}    # match &quot;a &quot;&quot; delimited string&quot;
   $RE{delimited}{-delim=&gt;'/'}               # match /a \/ delimited string/
   $RE{delimited}{-delim=&gt;q{'&quot;}}             # match &quot;string&quot; or 'string'
   $RE{delimited}{-delim=&gt;&quot;(&quot;}{-cdelim=&gt;&quot;)&quot;} # match (string)
</pre>
<p>Under &quot;-keep&quot; (See Regexp::Common):</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire match</dd> 
<dt>$2</dt> 
<dd>captures the opening delimiter</dd> 
<dt>$3</dt> 
<dd>captures delimited portion of the string</dd> 
<dt>$4</dt> 
<dd>captures the closing delimiter</dd>
</dl> <h3>$RE{quoted}{-esc}</h3>
<p>A synonym for &quot;$RE {delimited} {-delim =&gt; q {'&quot;`}} {...}&quot;.</p> <h3>$RE {bquoted} {-esc}</h3>
<p>This is a pattern which matches delimited strings, where the delimiters are a set of matching brackets. Currently, this comes 85 pairs. This includes the 60 pairs of bidirection paired brackets, as listed in &lt;http://www.unicode.org/Public/UNIDATA/BidiBrackets.txt&gt;.</p>
<p>The other 25 pairs are the quotation marks, the double quotation marks, the single and double pointing quoation marks, the heavy single and double commas, 4 pairs of top-bottom parenthesis and brackets, 9 pairs of presentation form for vertical brackets, and the low paraphrase, raised omission, substitution, double substitution, and transposition brackets.</p>
<p>In a future update, pairs may be added (or deleted).</p>
<p>This pattern requires perl 5.14.0 or higher.</p>
<p>For a full list of bracket pairs, inspect the output of &quot;Regexp::Common::delimited::bracket_pair ()&quot;, which returns a list of two element arrays, each holding the Unicode names of matching pair of delimiters.</p>
<p>The &quot;{-esc =&gt; <i>S</i> }&quot; works as in the &quot;$RE {delimited}&quot; pattern.</p>
<p>If &quot;{-keep}&quot; is given, the following things will be captured:</p>
<dl> 
<dt>$1</dt> 
<dd>captures the entire match</dd> 
<dt>$2</dt> 
<dd>captures the opening delimiter</dd> 
<dt>$3</dt> 
<dd>captures delimited portion of the string</dd> 
<dt>$4</dt> 
<dd>captures the closing delimiter</dd>
</dl> <h2>SEE ALSO</h2>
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
