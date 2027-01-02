---
title: "pdf2baresvg(1)"
name: "pdf2baresvg"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pdf2baresvg/"
description: "pdf2baresvg – PDF to bare SVG convertor"
---

<p>pdf2baresvg – PDF to bare SVG convertor</p> <h2>SYNOPSIS</h2>
<pre><code>pdf2baresvg pdffile svgfile [page number]</code></pre><h2>DESCRIPTION</h2>
<p><b>pdf2baresvg</b> launches the command pdf2svg and simplifies its output.</p>
<p>pdf2svg is a tiny command-line utility using Cairo and Poppler to convert PDF documents into SVG files. Its ouput is a standalone SVG file which comes with an XML header.</p>
<p>In some cases, the XML header is not useful; for instance when one wants to embed the SVG output as an element in some HTML page.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>[some page label]</b></dt> 
<dd>The third parameter is optional and serves as a page selector. If omitted it defaults to the first page of the passed PDF. If passed it must be a valid page label (typically it is a value such as “iii” or “3”).</dd> 
<dt><b>all</b></dt> 
<dd>This special selector causes the program to iterate over all pages in the PDF. Because it cannot save multiple pages into one single SVG the second parameter is expected to contain a sensible file specification: <b>pdf2baresvg</b> document.pdf output-page%d.svg all This selector is not encouraged for use with <b>pdf2baresvg</b> since the XML header will not be removed from output files.</dd> 
<dt><b>-h</b> or <b>--help</b></dt> 
<dd>Show this message and exit.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>pdf2svg</b> (1)</p> <h2>AUTHOR</h2>
<dl> 
<dt>Georges Khaznadar &lt;georgesk@debian.org&gt;</dt> 
<dd>Wrote this manpage for the Debian system.</dd>
</dl> <h2>COPYRIGHT</h2>
<p>Copyright © 2024 Georges Khaznadar</p>
<p>This manual page was written for the Debian system (and may be used by others).</p>
<p>This manual page is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation as version 2 of the License.</p>
<p>This manual page is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program. If not, see &lt;http://www.gnu.org/licenses/&gt;</p>
<p>On Debian systems, the complete text of the GNU General Public License version 2 can be found in “/usr/share/common-licenses/GPL-2”.</p>
