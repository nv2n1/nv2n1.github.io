---
title: "HTML::FormatText::Netrik(3)"
name: "html-formattext-netrik"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-netrik/"
description: "HTML::FormatText::Netrik – format HTML as plain text using netrik"
---

<p>HTML::FormatText::Netrik – format HTML as plain text using netrik</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Netrik;
 $text = HTML::FormatText::Netrik-&gt;format_file ($filename);
 $text = HTML::FormatText::Netrik-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Netrik-&gt;new;
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Netrik&quot; turns HTML into plain text using the &quot;netrik&quot; program.</p>

<p>&lt;http://netrik.sourceforge.net/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by netrik.</p>
<p>&quot;netrik&quot; normally emits colour escape sequences but that is disabled here (its &quot;--bw&quot; option) to get plain text.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions and options, with the following caveats,</p>
<dl> 
<dt>&quot;input_charset&quot;, &quot;output_charset&quot;</dt> 
<dd>These charset overrides have no effect. Input might be single-byte only, and output probably follows the input (as of netrik 1.15.7).</dd>
</dl> <h2>BUGS</h2>
<p>&quot;netrik&quot; version 1.16.1 initializes curses even when doing just a &quot;--dump&quot;, so if you have a &quot;TERM&quot; environment variable then it must be a terminal type known to curses (<b><a href="/docs/linux/man/5-terminfo/">terminfo</a></b>(5)). If you have no &quot;TERM&quot; setting then &quot;HTML::FormatText::Netrik&quot; runs &quot;netrik&quot; with &quot;TERM=dumb&quot; so the code here works in a bare environment. (But no attempt is made here to validate or correct an existing &quot;TERM&quot; value.)</p> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b>netrik</b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
