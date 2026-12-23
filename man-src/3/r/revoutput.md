---
title: "revoutput(3)"
name: "revoutput"
section: "3"
letter: "r"
url: "/docs/linux/man/3-revoutput/"
description: "revoutput – Reverse output strings sample extension"
---

<p>revoutput – Reverse output strings sample extension</p> <h2>SYNOPSIS</h2>
<p>@load "revoutput"</p><p>BEGIN { REVOUT = 1 } # Reverse all output strings</p><h2>DESCRIPTION</h2>
<p>The <i>revoutput</i> extension adds a simple output wrapper that reverses the characters in each output line. It's main purpose is to show how to write an output wrapper, although it may be mildly amusing for the unwary.</p> <h2>EXAMPLE</h2>
<pre>@load &quot;revoutput&quot;
BEGIN {
    REVOUT = 1
    print &quot;hello, world&quot; &gt; &quot;/dev/stdout&quot;
}</pre>
<p>The output from this program is:</p>

<pre>dlrow ,olleh</pre> <h2>BUGS</h2>
<p>This extension does not affect the default standard output.</p> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i>filefuncs</i>(3am), <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>inplace</i>(3am), <i>ordchr</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>readfile</i>(3am), <i>rwarray</i>(3am), <i><a href="/docs/linux/man/3-time/">time</a></i>(3am).</p> <h2>AUTHOR</h2>
<p>Arnold Robbins, <b>arnold@skeeve.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2018, Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
