---
title: "HTML::FormatText::Html2text(3)"
name: "html-formattext-html2text"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-html2text/"
description: "HTML::FormatText::Html2text – format HTML as plain text using html2text"
---

<p>HTML::FormatText::Html2text – format HTML as plain text using html2text</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Html2text;
 $text = HTML::FormatText::Html2text-&gt;format_file ($filename);
 $text = HTML::FormatText::Html2text-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Html2text-&gt;new;
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Html2text&quot; turns HTML into plain text using the &quot;html2text&quot; program.</p>

<p>&lt;http://www.mbayer.de/html2text/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by html2text.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions and options, with the following caveats,</p>
<dl> 
<dt>&quot;input_charset&quot;</dt> 
<dd>Currently this option has no effect. Input generally has to be latin-1 only, though the Debian extended &quot;html2ext&quot; interprets a &quot;&lt;meta&gt;&quot; charset directive in the HTML header. <p>Various &quot;&amp;&quot; style named or numbered entities are recognised and result in suitable output. The suggestion would be entitized input for maximum portability among &quot;html2text&quot; versions.</p> </dd> 
<dt>&quot;output_charset&quot;</dt> 
<dd>If set to &quot;ascii&quot; or &quot;ANSI_X3.4-1968&quot; (both case-insensitive) the &quot;html2text -ascii&quot; option is used, when available (&quot;html2text&quot; 1.3.2 from Jan 2004). <p>If set to &quot;UTF-8&quot; then Debian extension &quot;-utf8&quot; option is used (circa 2009).</p> <p>Apart from this there's no control over the output charset.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b><a href="/docs/linux/man/1-html2text/">html2text</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
