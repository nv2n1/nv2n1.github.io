---
title: "iconx(1)"
name: "iconx"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iconx/"
description: "icon – execute Icon program"
---

<p>icon – execute Icon program</p> <h2>SYNOPSIS</h2>
<pre><code>icon sourcefile [ arg ... ]
icon -P 'program' [ arg ... ]</code></pre><h2>DESCRIPTION</h2>
<p><i>Icon</i> is a simple interface for executing programs written in the Icon programming language. The source code is translated and linked, then executed with the given list of arguments.</p>
<p>Without <b>-P</b>, a single source file is read; its name must be given exactly and need not end in <b>.icn</b>. A sourcefile name of <b>-</b> reads the source code from standard input.</p>
<p>With <b>-P</b>, a small program can be embedded within a larger shell script. In this case the <i>program</i> argument is a complete Icon program, typically given as a multi-line quoted string.</p>
<p>Translation and linking is silent, suppressing progress messages, and undeclared identifiers are diagnosed. This mirrors the behavior of the <i>icont</i> command when run with <b>-s</b> and <b>-u</b> options.</p>
<p>An Icon source file can be made directly executable by setting the appropriate permission bits and beginning it with a shell header. If the first line of the file is <br/> <b>#!/usr/bin/env icon</b> <br/> then <i>icon</i> is found on the command search path and called to process the program upon execution.</p> <h2>ENVIRONMENT</h2>
<p>The environment variables described under <i>icont</i>(1) can also be used with the <i>icon</i> command. Normally, none of these are needed. The directory containing <i>sourcefile</i> is searched first for any <b>$include</b> files.</p> <h2>SEE ALSO</h2>
<p><b>icont</b>(1), the full-featured interface supporting separate compilation, multiple source files, and other features.</p>
<p><i>The Icon Programming Language</i>. <br/> Griswold and Griswold, Peer-to-Peer, third edition, 1996. <br/> http://www.cs.arizona.edu/icon/lb3.htm.</p>
<p><i>Graphics Programming in Icon</i>. <br/> Griswold, Jeffery, and Townsend, Peer-to-Peer, 1998. <br/> http://www.cs.arizona.edu/icon/gb/index.htm.</p>
<p><i>The Icon Programming Language</i>. <br/> http://www.cs.arizona.edu/icon/.</p>
