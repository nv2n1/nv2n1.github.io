---
title: "HTML::FormatText::W3m(3)"
name: "html-formattext-w3m"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-w3m/"
description: "HTML::FormatText::W3m – format HTML as plain text using w3m"
---

<p>HTML::FormatText::W3m – format HTML as plain text using w3m</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::W3m;
 $text = HTML::FormatText::W3m-&gt;format_file ($filename);
 $text = HTML::FormatText::W3m-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::W3m-&gt;new (rightmargin =&gt; 60);
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::W3m&quot; turns HTML into plain text using the &quot;w3m&quot; program.</p>

<p>&lt;http://sourceforge.net/projects/w3m&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by w3m.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions and options, all of which are supported by &quot;HTML::FormatText::W3m&quot;.</p> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b><a href="/docs/linux/man/1-w3m/">w3m</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
