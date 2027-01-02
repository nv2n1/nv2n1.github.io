---
title: "HTML::FormatText::Vilistextum(3)"
name: "html-formattext-vilistextum"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-vilistextum/"
description: "HTML::FormatText::Vilistextum – format HTML as plain text using vilistextum"
---

<p>HTML::FormatText::Vilistextum – format HTML as plain text using vilistextum</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Vilistextum;
 $text = HTML::FormatText::Vilistextum-&gt;format_file ($filename);
 $text = HTML::FormatText::Vilistextum-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Vilistextum-&gt;new;
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Vilistextum&quot; turns HTML into plain text using the &quot;vilistextum&quot; program.</p>

<p>&lt;http://bhaak.net/vilistextum/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by vilistextum.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions and options, with the following caveats,</p>
<dl> 
<dt>&quot;input_charset&quot;</dt> 
<dd>There's no &quot;input_charset&quot; option yet. (&quot;vilistextum&quot; has a &quot;-y&quot; option but it might be only a default, with the document &quot;&lt;meta&gt;&quot; taking precedence, whereas the intention of &quot;input_charset&quot; is to override the document.)</dd> 
<dt>&quot;output_charset&quot;</dt> 
<dd>Charset &quot;UTF-8&quot; can be given for UTF-8 output. This passes &quot;-u&quot; to &quot;vilistextum&quot;, which is only available if built with &quot;--enable-multibyte&quot; (as of its version 2.6.9).</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b>vilistextum</b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
