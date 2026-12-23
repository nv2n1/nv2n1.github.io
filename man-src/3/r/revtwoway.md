---
title: "revtwoway(3)"
name: "revtwoway"
section: "3"
letter: "r"
url: "/docs/linux/man/3-revtwoway/"
description: "revtwoway – Reverse strings sample two-way processor extension"
---

<p>revtwoway – Reverse strings sample two-way processor extension</p> <h2>SYNOPSIS</h2>
<p>@load "revtwoway"</p><pre><code>BEGIN {
    cmd = "/magic/mirror"
    print "hello, world" |&amp; cmd
    cmd |&amp; getline result
    print result
    close(cmd)
}</code></pre><h2>DESCRIPTION</h2>
<p>The <i>revtwoway</i> extension adds a simple two-way processor that reverses the characters in each line sent to it for reading back by the AWK program. It's main purpose is to show how to write a two-way extension, although it may also be mildly amusing.</p> <h2>SEE ALSO</h2>
<p><i>GAWK: Effective AWK Programming</i>, <i>filefuncs</i>(3am), <i><a href="/docs/linux/man/3-fnmatch/">fnmatch</a></i>(3am), <i>fork</i>(3am), <i>inplace</i>(3am), <i>ordchr</i>(3am), <i><a href="/docs/linux/man/3-readdir/">readdir</a></i>(3am), <i>readfile</i>(3am), <i>revoutput</i>(3am), <i>rwarray</i>(3am), <i><a href="/docs/linux/man/3-time/">time</a></i>(3am).</p> <h2>AUTHOR</h2>
<p>Arnold Robbins, <b>arnold@skeeve.com</b>.</p> <h2>COPYING PERMISSIONS</h2>
<p>Copyright © 2012, 2013, 2018, Free Software Foundation, Inc.</p>
<p>Permission is granted to make and distribute verbatim copies of this manual page provided the copyright notice and this permission notice are preserved on all copies.</p>
<p>Permission is granted to copy and distribute modified versions of this manual page under the conditions for verbatim copying, provided that the entire resulting derived work is distributed under the terms of a permission notice identical to this one.</p>
<p>Permission is granted to copy and distribute translations of this manual page into another language, under the above conditions for modified versions, except that this permission notice may be stated in a translation approved by the Foundation.</p>
