---
title: "docbook-to-man(1)"
name: "docbook-to-man"
section: "1"
letter: "d"
url: "/docs/linux/man/1-docbook-to-man/"
description: "docbook-to-man – convert DocBook SGML into roff -man macros"
---

<p>docbook-to-man – convert <b>DocBook</b> SGML into roff -man macros</p> <h2>SYNOPSIS</h2>
<pre><code>docbook-to-man [source.sgml] [&gt;] [destination.1]</code></pre><h2>DESCRIPTION</h2>
<p>The docbook-to-man tool is a batch converter that transforms UNIX-style manpages from the <b>DocBook</b> SGML DTD into nroff/troff -man macros.</p>
<p>docbook-to-man is the shell command that runs the low-level components to translate a single <b>DocBook</b> SGML document instance (whose document element is &lt;RefEntry&gt;) into pretty-much vanilla -man macros, with tables rendered in tbl.</p>
<p>This is not the original version by Fred Dalrymple, but one with the ANS Modifications by David Bolen (db3l@ans.net).</p>
<p>This manual page and some small changes are by W. Borgert debacle@debian.org for <b>Debian GNU/Linux</b>. Permission is granted to copy, distribute and/or modify this document under the terms of the GNU Free Documentation License, Version 1.1 or any later version published by the Free Software Foundation; with no Invariant Sections, no Front-Cover Texts and no Back-Cover Texts.</p> <h2>White space and special characters</h2>
<p>If you want to use tabs in your manpage you should use &lt;programlisting&gt;, &lt;literal&gt; or &lt;screen&gt; and invoke docbook-to-man with INSTANT_OPT set to a tab character. Be aware that multiple tabs will be collapsed into one.</p>
<p>When you want to collapse white space into one, you should invoke docbook-to-man with INSTANT_OPT set to a space character.</p>
<p>Special characters like \, ' or . will not be interpreted if you set INSTANT_OPT to a space or tab character.</p> <h2>ENVIRONMENT</h2>
<p>If the variable INSTANT_OPT is not set, the <b>instant(1)</b> is called with the parameter <b>-d</b> by docbook-to-man. If you don't want this, e.g. if you want to use some special characters literally in your SGML file, you can set INSTANT_OPT to just a space character:</p>
<p><b>INSTANT_OPT=&quot;</b> <b>&quot; docbook-to-man src.sgml &gt;</b> <b>dst.1</b></p>
<p>Note: The better way to use special characters like ^ or &gt; is to write them in the SGML way, i.e. &amp;caret; or &amp;gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 1996 X Consortium</p>
<p>Copyright (c) 1996 Dalrymple Consulting</p>
<p>Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the &quot;Software&quot;), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:</p>
<p>The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.</p>
<p>THE SOFTWARE IS PROVIDED &quot;AS IS&quot;, WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE X CONSORTIUM OR DALRYMPLE CONSULTING BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.</p>
<p>Except as contained in this notice, the names of the X Consortium and Dalrymple Consulting shall not be used in advertising or otherwise to promote the sale, use or other dealings in this Software without prior written authorization.</p> <h2>See also</h2>
<p>instant(1) and transpec(5)</p>
