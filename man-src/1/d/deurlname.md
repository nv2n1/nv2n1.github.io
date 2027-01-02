---
title: "deurlname(1)"
name: "deurlname"
section: "1"
letter: "d"
url: "/docs/linux/man/1-deurlname/"
description: "deurlname – Remove URL-encoded characters from file names."
---

<p>deurlname – Remove URL-encoded characters from file names.</p> <h2>SYNOPSIS</h2>
<pre><code>deurlname [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page document describes the <b>deurlname</b> command.</p>
<p><b>deurlname</b> will rename every file specified on the command line that has URL-encoded characters in its name. The URL-encoded characters will be translated into the corresponding byte values. That is, %20 will become space, %41 A and so on.</p> <h2>OPTIONS</h2>
<p>These programs follow the usual GNU command line syntax, with long options starting with two dashes (`-').</p>
<dl> 
<dt><b>-v, --verbose</b></dt> 
<dd>Display every rename done.</dd> 
<dt><b>--help</b></dt> 
<dd>Show summary of options.</dd> 
<dt><b>--version</b></dt> 
<dd>Output version information and exit.</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>AUTHOR</h2>
<p>The author of <b>renameutils</b> and this manual page is Oskar Liljeblad &lt;<i>oskar@osk.mine.nu</i>&gt;.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2001, 2002, 2004, 2005, 2007, 2008 Oskar Liljeblad</p>
<p>This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p>
