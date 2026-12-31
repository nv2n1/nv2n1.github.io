---

title: "ot2kpx(1)"
name: "ot2kpx"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ot2kpx/"
description: "ot2kpx – extract kerning information from OpenType fonts"
---

<p>ot2kpx – extract kerning information from OpenType fonts</p> <h2>SYNOPSIS</h2>
<pre><code>ot2kpx [ -afm | -kpx | -lua ] &lt;fontfile&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>ot2kpx</b> extract the kerning data from OpenType fonts and prints it to &quot;stdout&quot;, either in Adobe's KPX format (for adding to an <i>afm</i> file) or as a Luatex custom feature, for use with the &quot;\directlua&quot; command.</p> <h2>OPTIONS AND ARGUMENTS</h2>
<dl> 
<dt><b>-help</b></dt> 
<dd>Print a short help text and exit.</dd> 
<dt><b>-version</b></dt> 
<dd>Print <b>ot2kpx</b>'s version and exit.</dd> 
<dt><b>-afm</b>, <b>-kpx</b></dt> 
<dd>Output the kerning data in Adobe's KPX format, as used in <i>afm</i> files. This is the default output format.</dd> 
<dt><b>-lua</b></dt> 
<dd>Output the kerning data as a Luatex custom font feature, to be included in a &quot;\directlua&quot; command.</dd> 
<dt><b>&lt;fontfile&gt;</b></dt> 
<dd>The OpenType font (both <i>otf</i> and <i>ttf</i> format are supported).</dd>
</dl> <h2>RESTRICTIONS</h2>
<dl> 
<dt><b>-</b></dt> 
<dd><b>ot2kpx</b> doesn't implement all of the OpenType specification. Things that are missing include: support for font files containing multiple fonts, LookupTables with LookupTypes other than 2, &quot;kern&quot; tables with format other than 0 and ValueRecords with other types of data than just XAdvance data. <p>Most of these limitations won't matter, since the missing features are rare (the only fonts I know of that use them are the non-western fonts that come with Adobe Reader). Furthermore, many of these features define (according to the OpenType specification) <i>&quot;subtle, device-dependent</i> <i>adjustments at specific font sizes or device resolutions&quot;</i>; since there's no way to express such adjustments in <i>afm</i> format, ignoring them seems to be the only option anyway.</p> </dd> 
<dt><b>-</b></dt> 
<dd><b>ot2kpx</b> collects kerning data first from the &quot;kern&quot; table, then from all LookupTables associated with the &quot;kern&quot; feature; if a kerning pair occurs multiple times, the first value seen is chosen. There are (or may be) several issues with this approach:</dd>
</dl> <ul> <li>The OpenType specification says that fonts in <i>otf</i> format shouldn't use the &quot;kern&quot; table at all, just the lookups from the &quot;GPOS&quot; table. Many such fonts do, however, contain a &quot;kern&quot; table, but no &quot;GPOS&quot; table; so we use the &quot;kern&quot; table anyway.</li> <li>Instead of reading all LookupTables, it might be better to let the user specify a script and language and process only the LookupTables for those values. However, at least in the fonts I checked, all script/language combinations eventually point to the <i>same</i> &quot;kern&quot; LookupTables, so this approach wouldn't make any difference (apart from further complicating the code).</li>
</ul>  <h2>AUTHOR</h2>
<p>Marc Penninga &lt;marcpenninga@gmail.com&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2005-2026 Marc Penninga.</p> <h2>LICENSE</h2>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation, either version 2 of the License, or (at your option) any later version. A copy of the GNU General Public License is included with <b>ot2kpx</b>; see the file <i>GPLv2.txt</i>.</p> <h2>DISCLAIMER</h2>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p> <h2>VERSION</h2>
<p>This document describes <b>ot2kpx</b> version 20260706.</p> <h2>RECENT CHANGES</h2>
<p>(See the source code for the rest of the story.)</p>
<dl> 
<dt><i>2019-05-20</i></dt> 
<dd>Added the <i>-version</i> option.</dd> 
<dt><i>2019-04-15</i></dt> 
<dd>Added the <i>-lua</i> command-line option to get output in Luatex's custom feature format.</dd>
</dl>
