---
title: "HTML::FormatText::Zen(3)"
name: "html-formattext-zen"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-zen/"
description: "HTML::FormatText::Zen – format HTML as plain text using zen"
---

<p>HTML::FormatText::Zen – format HTML as plain text using zen</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Zen;
 $text = HTML::FormatText::Zen-&gt;format_file ($filename);
 $text = HTML::FormatText::Zen-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Zen-&gt;new;
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Zen&quot; turns HTML into plain text using the &quot;zen&quot; program.</p>

<p>&lt;http://www.nocrew.org/software/zen/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by zen.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions. The margins options work but nothing else.</p>
<dl> 
<dt>&quot;rightmargin&quot;</dt> 
<dd>As of zen version 0.2.3 there is no right margin option.</dd> 
<dt>&quot;input_charset&quot;, &quot;output_charset&quot;</dt> 
<dd>As of zen version 0.2.3 the input charset is always latin-1 and output is always latin-1. Entities in the input seem to be truncated to 8-bits for the output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b>zen</b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
