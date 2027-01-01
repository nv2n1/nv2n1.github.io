---
title: "cleanname(1)"
name: "cleanname"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cleanname/"
description: "cleanname – clean a path name"
---

<p>cleanname – clean a path name</p> <h2>SYNOPSIS</h2>
<pre><code>cleanname [ -d pwd ] names ...</code></pre><h2>DESCRIPTION</h2>
<p>For each file name argument, <i>cleanname</i>, by lexical processing only, prints the shortest equivalent string that names the same (possibly hypothetical) file. It eliminates multiple and trailing slashes, and it lexically interprets <b>.</b> and <b>..</b> directory components in the name. If the <b>-d</b> option is present, unrooted names are prefixed with <i>pwd</i><b>/</b> before processing.</p> <h2>SOURCE</h2>
<p><b>/src/cmd/cleanname.c</b></p> <h2>SEE ALSO</h2>
<p><i>cleanname</i>(3).</p>
