---
title: "HTML::FormatText::Elinks(3)"
name: "html-formattext-elinks"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-elinks/"
description: "HTML::FormatText::Elinks – format HTML as plain text using elinks"
---

<p>HTML::FormatText::Elinks – format HTML as plain text using elinks</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Elinks;
 $text = HTML::FormatText::Elinks-&gt;format_file ($filename);
 $text = HTML::FormatText::Elinks-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Elinks-&gt;new (rightmargin =&gt; 60);
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Elinks&quot; turns HTML into plain text using the &quot;elinks&quot; program.</p>

<p>&lt;http://elinks.cz/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by elinks.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions and options, all of which are supported by &quot;HTML::FormatText::Elinks&quot; with the following caveats.</p>
<dl> 
<dt>&quot;input_charset&quot;</dt> 
<dd>As of Elinks 0.12pre2 (Oct 2008) has various unibyte input charsets but the only multibyte input charset accepted is utf-8. You could recode others to utf-8 if necessary (but this module doesn't attempt to do that automatically).</dd>
</dl>
<p>Elinks can be a little picky about its charset names. This module attempts to ease that by for instance turning &quot;latin-1&quot; (not accepted) into &quot;latin1&quot; (which is accepted). A full name &quot;ISO-8859-1&quot; etc is accepted too.</p> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b><a href="/docs/linux/man/1-elinks/">elinks</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2012, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
