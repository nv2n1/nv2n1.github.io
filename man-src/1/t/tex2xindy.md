---
title: "tex2xindy(1)"
name: "tex2xindy"
section: "1"
letter: "t"
url: "/docs/linux/man/1-tex2xindy/"
description: "tex2xindy – a preprocessor of the xindy index processor"
---

<p>tex2xindy – a preprocessor of the xindy index processor</p> <h2>SYNOPSIS</h2>
<pre><code> tex2xindy [-o] [attr_file]</code></pre><h2>DESCRIPTION</h2>
<p><b>tex2xindy</b> transforms a LaTeX index file &quot;.idx&quot; (or an &quot;.aux&quot; file) into a <b>xindy</b> raw index file.</p>
<p>It is a filter that reads from <i>stdin</i> a file in the input format of LaTeX's raw index file, i.e., with &quot;\indexentry&quot; tags. It outputs on <i>stdout</i> a <b>xindy</b> raw index file, i.e., with &quot;indexentry&quot; clauses.</p>
<p>If the option <b>-o</b> is not specified, <b>tex2xindy</b> handles ^^-notation of TeX and outputs the octet that is represented: &quot;^^ab&quot; in the input gets output as the octet 0xab. If &quot;^^^^abcd&quot; or &quot;^^^^^^^^abcdefab&quot; are detected, they are output as is.</p>
<p>If the option <b>-o</b> is specified, <b>tex2xindy</b> operates in <i>Omega</i> <i>mode</i> and handles its ^^-notation: Then &quot;^^ab&quot;, &quot;^^^^abcd&quot;, and &quot;^^^^^^^^abcdefab&quot; represent Unicode characters with code points 0xab, 0xabcd, and 0xabcdefab respectively. They are output in UTF-8 encoding.</p>
<p>If the optional argument <i>attr_file</i> is specified, <b>tex2xindy</b> writes all index key attributes into this file.</p> <h2>DEFICITS</h2>
<p>This program was written since it was not easily possible to extract the parser from the old makeindex system. Therefore it does not find all errors in the input as the <i><a href="/docs/linux/man/1-makeindex/">makeindex</a></i>(1) version.</p>
<p>Additionally it uses only the default input specifiers of <i><a href="/docs/linux/man/1-makeindex/">makeindex</a></i>(1). If other input specifiers (cf. manual page of <i><a href="/docs/linux/man/1-makeindex/">makeindex</a></i>(1)) are needed, the input specifiers (starting from the pattern &quot;KEYWORD&quot;, see below) must be changed and the program must be recompiled.</p>
<p>The particular missing feature is configuration of the quote and the actual characters, maybe also the escape, subitem (level), and encap characters. Argument and range delimiters seem to be less of a problem.</p>
<p>In fact, input markup handling (and thus <b>tex2xindy</b>) should be incorporated into the <b>xindy</b> kernel, to be able to specify configuration in xindy style files.</p> <h2>SEE ALSO</h2>
<p><i>texindy</i>(1), <i>xindy</i>(1), <i><a href="/docs/linux/man/1-makeindex/">makeindex</a></i>(1)</p> <h2>AUTHOR</h2>
<p>Roger Kehr, Institut fuer Theoretische Informatik, TU Darmstadt</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (c) 1996,1997 Roger Kehr. Copyright (c) 2006 Joachim Schrod.</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 675 Mass Ave, Cambridge, MA 02139, USA.</p>
