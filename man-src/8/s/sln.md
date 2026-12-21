---
title: "sln(8)"
name: "sln"
section: "8"
letter: "s"
url: "/docs/linux/man/8-sln/"
description: "sln – create symbolic links"
---

<p>sln – create symbolic links</p> <h2>SYNOPSIS</h2>
<pre><code>sln source dest
sln filelist</code></pre><h2>DESCRIPTION</h2>
<p>The <b>sln</b> program creates symbolic links. Unlike the <b><a href="/docs/linux/man/1-ln/">ln</a></b>(1) program, it is statically linked. This means that if for some reason the dynamic linker is not working, <b>sln</b> can be used to make symbolic links to dynamic libraries.</p>
<p>The command line has two forms. In the first form, it creates <i>dest</i> as a new symbolic link to <i>source</i>.</p>
<p>In the second form, <i>filelist</i> is a list of space-separated pathname pairs, and the effect is as if <b>sln</b> was executed once for each line of the file, with the two pathnames as the arguments.</p>
<p>The <b>sln</b> program supports no command-line options.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ln/">ln</a></b>(1), <b>ld.so</b>(8), <b><a href="/docs/linux/man/8-ldconfig/">ldconfig</a></b>(8)</p>
