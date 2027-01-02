---
title: "HTML::FormatText::Lynx(3)"
name: "html-formattext-lynx"
section: "3"
letter: "h"
url: "/docs/linux/man/3-html-formattext-lynx/"
description: "HTML::FormatText::Lynx – format HTML as plain text using lynx"
---

<p>HTML::FormatText::Lynx – format HTML as plain text using lynx</p> <h2>SYNOPSIS</h2>
<pre><code> use HTML::FormatText::Lynx;
 $text = HTML::FormatText::Lynx-&gt;format_file ($filename);
 $text = HTML::FormatText::Lynx-&gt;format_string ($html_string);
 $formatter = HTML::FormatText::Lynx-&gt;new (rightmargin =&gt; 60);
 $tree = HTML::TreeBuilder-&gt;new_from_file ($filename);
 $text = $formatter-&gt;format ($tree);</code></pre><h2>DESCRIPTION</h2>
<p>&quot;HTML::FormatText::Lynx&quot; turns HTML into plain text using the &quot;lynx&quot; program.</p>

<p>&lt;http://lynx.isc.org/&gt;</p>
<p>The module interface is compatible with formatters like &quot;HTML::FormatText&quot;, but all parsing etc is done by lynx.</p>
<p>See &quot;HTML::FormatExternal&quot; for the formatting functions and options, all of which are supported by &quot;HTML::FormatText::Lynx&quot;, with the following caveats</p>
<dl> 
<dt>&quot;leftmargin&quot;, &quot;rightmargin&quot;</dt> 
<dd>Prior to the &quot;-nomargins&quot; option of Lynx 2.8.6dev.12 (June 2005) an additional 3 space margin is always applied within the requested left and right positions.</dd> 
<dt>&quot;input_charset&quot;, &quot;output_charset&quot;</dt> 
<dd>Note that &quot;latin-1&quot; etc is not accepted, it must be &quot;iso-8859-1&quot; etc. <p>&quot;output_charset&quot; becomes the &quot;-display_charset&quot; option and can't be used on very old &quot;lynx&quot; which doesn't have that option (eg. lynx circa 2.8.1). Perhaps in the future &quot;output_charset&quot; could be dropped if it's already what will be output, or throw a Perl error when unsupported.</p> </dd>
</dl> <h3>Extra Options</h3>
<dl> 
<dt>&quot;justify&quot; (boolean)</dt> 
<dd>If true then &quot;-justify&quot; is passed to lynx to have all lines in the paragraph padded out with extra spaces to the given &quot;rightmargin&quot; (or default right margin).</dd> 
<dt>&quot;unique_links&quot; (boolean)</dt> 
<dd>If true then &quot;-unique_urls&quot; is passed to have lynx give its link footnotes just once for each distinct URL, re-used when the same URL occurs more than once in the document. This module option is per HTML::FormatText::WithLinks.</dd>
</dl> <h2>SEE ALSO</h2>
<p>HTML::FormatExternal, <b><a href="/docs/linux/man/1-lynx/">lynx</a></b>(1)</p> <h2>HOME PAGE</h2>
<p>&lt;http://user42.tuxfamily.org/html-formatexternal/index.html&gt;</p> <h2>LICENSE</h2>
<p>Copyright 2008, 2009, 2010, 2013, 2015 Kevin Ryde</p>
<p>HTML-FormatExternal is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 3, or (at your option) any later version.</p>
<p>HTML-FormatExternal is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with HTML-FormatExternal. If not, see &lt;http://www.gnu.org/licenses/&gt;.</p>
