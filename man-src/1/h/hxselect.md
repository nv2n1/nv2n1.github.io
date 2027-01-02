---
title: "hxselect(1)"
name: "hxselect"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxselect/"
description: "hxselect – extract elements or attributes that match a (CSS) selector"
---

<p>hxselect – extract elements or attributes that match a (CSS) selector</p> <h2>SYNOPSIS</h2>
<pre><code>hxselect [ -i ] [ -c ] [ -l language ] [ -s separator ] selectors</code></pre><h2>DESCRIPTION</h2>
<p><b>hxselect</b> reads a well-formed XML document and outputs all elements and attributes that match one of the CSS selectors that are given as an argument. For example</p>

<pre>hxselect ol li:first-child
</pre>
<p>selects the first li (list item in XHTML) in an ol (ordered list).</p>
<p>If there are multiple selectors, they must be separated by commas. For example,</p>

<pre>hxselect p + ul, blockquote ol
</pre>
<p>selects all ul elements that follow a p and all ol elements that are descendants of a blockquote element.</p>
<p>The command operates on the standard input.</p>
<p><b>hxselect</b> assumes that class selectors (&quot;.foo&quot;) refer to an attribute called &quot;class&quot; and that ID selectors (&quot;#foo&quot;) refer to an attribute called &quot;id&quot;.</p>
<p>The experimental attribute node selector '::attr(<i>name</i>)' is supported and selects the attribute of that name.</p>
<p>Comments and processing instructions are ignored, i.e., they are read but never written.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Match case-insensitively. Useful for HTML and some other SGML-based languages.</dd> 
<dt><b>-c</b></dt> 
<dd>Print content only. Without <b>-c</b>, the start and end tag of the matched element are printed as well; with <b>-c</b> only the contents of the matched element are printed. If an attribute rather than an element is selected (::attr() selector), only the value of the attribute is printed.</dd> 
<dt><b>-l</b><i> language</i></dt> 
<dd>Sets the default language, in case the root element doesn't have an xml:lang attribute (default: none). Example: <b>-l en</b></dd> 
<dt><b>-s</b><i> separator</i></dt> 
<dd>A string to print after each match (default: empty). Accepts C-like escapes. Example: <b>-s ' 0(aq</b> to print an empty line after each match.</dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>selectors</i></dt> 
<dd>One or more comma-separated selectors. Most selectors from CSS level 3 are supported, with the exception of selectors that require interaction (e.g., ':active') or layout (e.g., ':first-line).</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>xml2asc</b>(1), <b>hxnormalize</b>(1), <b>hxremove</b>(1), <b>UTF-8</b> (RFC 2279)</p>
