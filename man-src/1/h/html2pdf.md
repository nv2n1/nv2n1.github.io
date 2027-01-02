---
title: "html2pdf(1)"
name: "html2pdf"
section: "1"
letter: "h"
url: "/docs/linux/man/1-html2pdf/"
description: "html2pdf – Convert HTML to PDF"
---

<p>html2pdf – Convert HTML to PDF</p> <h2>SYNOPSIS</h2>
<p>html2pdf [ -l ] [ -e encoding ] [ -f font ] [ -s size ] input.html [ output.pdf ]</p><p>If input.html is not given, reads HTML from standard input.</p><p>If output.pdf is not given, writes PDF to the same name as the input file with an additional .pdf suffix, or to standard output if it's being redirected to somewhere other than a terminal.</p><p>If encoding is not given, the input encoding defaults to "utf-8".</p><p>If font is not given, the base font family defaults to "Helvetica". The value of font can be a truetype font file, one of the PDF core fonts, or one of: "traditional"/"simplified"/"korean"/"japanese".</p><p>If size is not given, the base font size defaults to 12 points.</p><p>If -l is specified, the output uses landscape layout.</p><h2>AUTHORS</h2>
<p>Audrey Tang &lt;cpan@audreyt.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright 2004-2008 by Audrey Tang &lt;cpan@audreyt.org&gt;.</p>
<p>This software is released under the MIT license cited below.</p> <h3>The &quot;MIT&quot; License</h3>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
