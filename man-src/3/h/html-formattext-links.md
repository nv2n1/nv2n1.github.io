---
title: "HTML::FormatText::Links(3)"
name: "html-formattext-links"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-links/"
description: "HTML::FormatText::Links – format HTML as plain text using links"
---

<p>HTML::FormatText::Links – format HTML as plain text using links</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Links;
 $text = HTML::FormatText::Links-&gt;format_file ($filename);
 $text = HTML::FormatText::Links-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Links-&gt;new (rightmargin =&gt; 60);
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Links&quot; turns HTML into plain text using the &quot;links&quot; program.</p>

<p>&lt;http://links.twibright.com/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by links. See &quot;HTML::FormatExternal&quot; for the formatting functions and options, all of which are supported by &quot;HTML::FormatText::Links&quot;, with the following caveats.</p>
<dl> 
<dt>&quot;leftmargin&quot;, &quot;rightmargin&quot;</dt> 
<dd>In past versions of links without the &quot;-html-margin&quot; option you always get an extra 3 spaces within the requested left and right margins.</dd> 
<dt>&quot;input_charset&quot;, &quot;output_charset&quot;</dt> 
<dd>An output charset requires Links 2.0 or higher (or some such version), and as of 2.2 the output cannot be UTF-8 (though the input can be). Various unicode inputs are turned into reasonable output though, for example smiley face U+263A becomes &quot;:-)&quot;.</dd>
</dl>
<p>Links can be a bit picky about its charset names. This module attempts to ease that by for instance turning &quot;latin-1&quot; (not accepted) into &quot;latin1&quot; (which is accepted). A full &quot;ISO-8859-1&quot; etc is accepted too.</p> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b><a href="/docs/linux/man/1-links/">links</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
