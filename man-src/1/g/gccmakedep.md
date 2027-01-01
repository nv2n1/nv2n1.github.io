---
title: "gccmakedep(1)"
name: "gccmakedep"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gccmakedep/"
description: "gccmakedep – create dependencies in makefiles using 'gcc -M'"
---

<p>gccmakedep – create dependencies in makefiles using 'gcc -M'</p> <h2>SYNOPSIS</h2>
<pre><code>gccmakedep [ -sseparator ] [ -fmakefile ] [ -a ] [ -- options -- ] sourcefile ...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>gccmakedep</b> program calls 'gcc -M' to output <i>makefile</i> rules describing the dependencies of each <i>sourcefile</i>, so that <b><a href="/docs/linux/man/1-make/">make</a></b>(1) knows which object files must be recompiled when a dependency has changed.</p>
<p>By default, <b>gccmakedep</b> places its output in the file named <i>makefile</i> if it exists, otherwise <i>Makefile.</i> An alternate makefile may be specified with the <b>-f</b> option. It first searches the makefile for a line beginning with</p>
<p> # DO NOT DELETE</p>
<p>or one provided with the <b>-s</b> option, as a delimiter for the dependency output. If it finds it, it will delete everything following this up to the end of the makefile and put the output after this line. If it doesn't find it, the program will append the string to the makefile and place the output after that.</p> <h2>EXAMPLE</h2>
<p>Normally, <b>gccmakedep</b> will be used in a makefile target so that typing 'make depend' will bring the dependencies up to date for the makefile. For example,</p>
<pre>    SRCS = file1.c file2.c ...
    CFLAGS = -O -DHACK -I../foobar -xyz
    depend:
            gccmakedep -- $(CFLAGS) -- $(SRCS)</pre> <h2>OPTIONS</h2>
<p>The program will ignore any option that it does not understand, so you may use the same arguments that you would for <b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), including <b>-D</b> and <b>-U</b> options to define and undefine symbols and <b>-I</b> to set the include path.</p>
<dl> 
<dt><b>-a</b></dt> 
<dd>Append the dependencies to the file instead of replacing existing dependencies.</dd> 
<dt><b>-f</b><i>makefile</i></dt> 
<dd>Filename. This allows you to specify an alternate makefile in which <b>gccmakedep</b> can place its output. Specifying “-” as the file name (that is, <b>-f-</b>) sends the output to standard output instead of modifying an existing file.</dd> 
<dt><b>-s</b><i>string</i></dt> 
<dd>Starting string delimiter. This option permits you to specify a different string for <b>gccmakedep</b> to look for in the makefile. The default is “# DO NOT DELETE”.</dd> 
<dt><b>--</b><i> options </i><b>--</b></dt> 
<dd>If <b>gccmakedep</b> encounters a double hyphen (--) in the argument list, then any unrecognized arguments following it will be silently ignored. A second double hyphen terminates this special treatment. In this way, <b>gccmakedep</b> can be made to safely ignore esoteric compiler arguments that might normally be found in a CFLAGS <b>make</b> macro (see the <b>EXAMPLE</b> section above). <b>-D</b>, <b>-I</b>, and <b>-U</b> options appearing between the pair of double hyphens are still processed normally.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-gcc/">gcc</a></b>(1), <b><a href="/docs/linux/man/1-make/">make</a></b>(1), <b><a href="/docs/linux/man/1-makedepend/">makedepend</a></b>(1).</p> <h2>AUTHOR</h2>
<p>The version of the <b>gccmakedep</b> included in this X.Org Foundation release was originally written by the XFree86 Project based on code supplied by Hongjiu Lu.</p>
<p>Colin Watson wrote this manual page, originally for the Debian Project, based partly on the manual page for <b><a href="/docs/linux/man/1-makedepend/">makedepend</a></b>(1).</p>
