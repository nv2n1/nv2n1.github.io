---
title: "hxremove(1)"
name: "hxremove"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hxremove/"
description: "hxremove – remove elements from an XML file by means of a CSS selector"
---

<p>hxremove – remove elements from an XML file by means of a CSS selector</p> <h2>SYNOPSIS</h2>
<pre><code>hxremove [ -i ] [ -l language ] selectors</code></pre><h2>DESCRIPTION</h2>
<p><b>hxremove</b> reads a well-formed XML document from standard input and writes it to standard output without any elements that match one of the CSS selectors that are given as argument. For example</p>

<pre>hxremove ol li:first-child
</pre>
<p>removes the first li (list item in XHTML) from every ol (ordered list).</p>
<p>If there are multiple selectors, they must be separated by commas. For example,</p>

<pre>hxremove p + ul, blockquote ol
</pre>
<p>removes all ul elements that follow a p element and also all ol elements that are descendants of a blockquote element.</p>
<p><b>hxremove</b> assumes that class selectors (&quot;.foo&quot;) refer to an attribute called &quot;class&quot;. And assumes that ID selectors (&quot;#foo&quot;) refer to an attribute called &quot;id&quot;.</p>
<p>To handle HTML files, make them well-formed XML first, e.g., with <b>hxnormalize -x</b>.</p>
<p>Compare with <b>hxselect</b>, which removes everything <i>but</i> the selected elements.</p> <h2>OPTIONS</h2>
<p>The following options are supported:</p>
<dl> 
<dt><b>-i</b></dt> 
<dd>Match case-insensitively. Useful for HTML and some other SGML-based languages.</dd> 
<dt><b>-l</b><i> language</i></dt> 
<dd>Sets the default language, in case the root element doesn't have an xml:lang attribute (default: none). Example: <b>-l en</b></dd>
</dl> <h2>OPERANDS</h2>
<p>The following operand is supported:</p>
<dl> 
<dt><i>selectors</i></dt> 
<dd>One or more comma-separated selectors. Most selectors from CSS level 3 are supported.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>asc2xml</b>(1), <b>xml2asc</b>(1), <b>hxnormalize</b>(1), <b>hxselect</b>(1), <b>UTF-8</b> (RFC 2279)</p>
