---
title: "Unicode::GCString(3)"
name: "unicode-gcstring"
section: "3"
letter: "u"
url: "/docs/linux/man/3-unicode-gcstring/"
description: "Unicode::GCString – String as Sequence of UAX #29 Grapheme Clusters"
---

<p>Unicode::GCString – String as Sequence of UAX #29 Grapheme Clusters</p> <h2>SYNOPSIS</h2>
<pre><code>    use Unicode::GCString;
    $gcstring = Unicode::GCString-&gt;new($string);</code></pre><h2>DESCRIPTION</h2>
<p>Unicode::GCString treats Unicode string as a sequence of <i>extended grapheme clusters</i> defined by Unicode Standard Annex #29 [UAX #29].</p>
<p><b>Grapheme cluster</b> is a sequence of Unicode character(s) that consists of one <b>grapheme base</b> and optional <b>grapheme extender</b> and/or <b>“prepend” character</b>. It is close in that people consider as <i>character</i>.</p> <h3>Public Interface</h3>
<p><i>Constructors</i></p>
<dl> 
<dt>new (STRING, [KEY =&gt; VALUE, ...])</dt> 
 
<dt>new (STRING, [LINEBREAK])</dt> 
<dd><i>Constructor</i>. Create new grapheme cluster string (Unicode::GCString object) from Unicode string STRING. <p>About optional KEY =&gt; VALUE pairs see &quot;Options&quot; in Unicode::LineBreak. On second form, Unicode::LineBreak object LINEBREAK controls breaking features.</p> <p><b>Note</b>: The first form was introduced by release 2012.10.</p> </dd> 
<dt>copy</dt> 
<dd><i>Copy constructor</i>. Create a copy of grapheme cluster string. Next position of new string is set at beginning.</dd>
</dl>
<p><i>Sizes</i></p>
<dl> 
<dt>chars</dt> 
<dd><i>Instance method</i>. Returns number of Unicode characters grapheme cluster string includes, i.e. length as Unicode string.</dd> 
<dt>columns</dt> 
<dd><i>Instance method</i>. Returns total number of columns of grapheme clusters defined by built-in character database. For more details see &quot;DESCRIPTION&quot; in Unicode::LineBreak.</dd> 
<dt>length</dt> 
<dd><i>Instance method</i>. Returns number of grapheme clusters contained in grapheme cluster string.</dd>
</dl>
<p><i>Operations as String</i></p>
<dl> 
<dt>as_string</dt> 
 
<dt>&quot;&quot;&quot;OBJECT&quot;&quot;&quot;</dt> 
<dd><i>Instance method</i>. Convert grapheme cluster string to Unicode string explicitly.</dd> 
<dt>cmp (STRING)</dt> 
 
<dt>STRING &quot;cmp&quot; STRING</dt> 
<dd><i>Instance method</i>. Compare strings. There are no oddities. One of each STRING may be Unicode string.</dd> 
<dt>concat (STRING)</dt> 
 
<dt>STRING &quot;.&quot; STRING</dt> 
<dd><i>Instance method</i>. Concatenate STRINGs. One of each STRING may be Unicode string. Note that number of columns (see <b>columns()</b>) or grapheme clusters (see <b>length()</b>) of resulting string is not always equal to sum of both strings. Next position of new string is that set on the left value.</dd> 
<dt>join ([STRING, ...])</dt> 
<dd><i>Instance method</i>. Join STRINGs inserting grapheme cluster string. Any of STRINGs may be Unicode string.</dd> 
<dt>substr (OFFSET, [LENGTH, [REPLACEMENT]])</dt> 
<dd><i>Instance method</i>. Returns substring of grapheme cluster string. OFFSET and LENGTH are based on grapheme clusters. If REPLACEMENT is specified, substring is replaced by it. REPLACEMENT may be Unicode string. <p>Note: This method cannot return the lvalue, unlike built-in <b>substr()</b>.</p> </dd>
</dl>
<p><i>Operations as Sequence of Grapheme Clusters</i></p>
<dl> 
<dt>as_array</dt> 
 
<dt>&quot;@{&quot;OBJECT&quot;}&quot;</dt> 
 
<dt>as_arrayref</dt> 
<dd><i>Instance method</i>. Convert grapheme cluster string to an array of grapheme clusters.</dd> 
<dt>eos</dt> 
<dd><i>Instance method</i>. Test if current position is at end of grapheme cluster string.</dd> 
<dt>item ([OFFSET])</dt> 
<dd><i>Instance method</i>. Returns OFFSET-th grapheme cluster. If OFFSET was not specified, returns next grapheme cluster.</dd> 
<dt>next</dt> 
 
<dt>&quot;&lt;&quot;OBJECT&quot;&gt;&quot;</dt> 
<dd><i>Instance method</i>, iterative. Returns next grapheme cluster and increment next position.</dd> 
<dt>pos ([OFFSET])</dt> 
<dd><i>Instance method</i>. If optional OFFSET is specified, set next position by it. Returns next position of grapheme cluster string.</dd>
</dl>
<p><i>Miscelaneous</i></p>
<dl> 
<dt>lbc</dt> 
<dd><i>Instance method</i>. Returns Line Breaking Class (See Unicode::LineBreak) of the first character of first grapheme cluster.</dd> 
<dt>lbcext</dt> 
<dd><i>Instance method</i>. Returns Line Breaking Class (See Unicode::LineBreak) of the last grapheme extender of last grapheme cluster. If there are no grapheme extenders or its class is CM, value of last grapheme base will be returned.</dd>
</dl> <h2>CAVEATS</h2>
<ul> <li>The grapheme cluster should not be referred to as &quot;grapheme&quot; even though Larry does.</li> <li>On Perl around 5.10.1, implicit conversion from Unicode::GCString object to Unicode string sometimes let &quot;utf8_mg_pos_cache_update&quot; cache be confused. <p>For example, instead of doing</p>  <pre>    $sub = substr($gcstring, $i, $j);
    </pre> <p>do</p>  <pre>    $sub = substr(&quot;$gcstring&quot;, $i, $j);
    $sub = substr($gcstring-&gt;as_string, $i, $j);
    </pre> </li> <li>This module implements <i>default</i> algorithm for determining grapheme cluster boundaries. Tailoring mechanism has not been supported yet.</li>
</ul> <h2>VERSION</h2>
<p>Consult $VERSION variable.</p> <h3>Incompatible Changes</h3>
<dl> 
<dt>Release 2013.10</dt> 

</dl> <dl> 
<dt>•</dt> 
<dd>The <b>new()</b> method can take non-Unicode string argument. In this case it will be decoded by iso-8859-1 (Latin 1) character set. That method of former releases would die with non-Unicode inputs.</dd>
</dl>  <h2>SEE ALSO</h2>
<p>[UAX #29] Mark Davis (ed.) (2009-2013). <i>Unicode Standard Annex #29: Unicode Text Segmentation</i>, Revisions 15-23. &lt;http://www.unicode.org/reports/tr29/&gt;.</p> <h2>AUTHOR</h2>
<p>Hatuka*nezumi - IKEDA Soji &lt;hatuka(at)nezumi.nu&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2009-2013 Hatuka*nezumi - IKEDA Soji.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
