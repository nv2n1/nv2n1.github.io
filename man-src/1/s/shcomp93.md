---
title: "shcomp93(1)"
name: "shcomp93"
section: "1"
letter: "s"
url: "/docs/linux/man/1-shcomp93/"
description: "shcomp93 – compile a ksh93 shell script"
---

<p>shcomp93 – compile a ksh93 shell script</p> <h2>SYNOPSIS</h2>
<pre><code>shcomp [ options ] [infile] [outfile]]</code></pre><h2>ORIGIN OF THIS MAN PAGE</h2>
<p>This man page was written by Christophe Martin &lt;Schplurtz@free.fr&gt; for the <b>Debian</b> <b>GNU/Linux</b> system. It is based on &quot;shcomp --man&quot; output.</p> <h2>DESCRIPTION</h2>
<p>Unless <i>-D</i> is specified, <b>shcomp</b> takes a shell script, <i>infile</i>, and creates a binary format file, <i>outfile</i>, that <b>ksh93</b> can read and execute with the same effect as the original script.</p>
<p>Since aliases are processed as the script is read, alias definitions whose value requires variable expansion will not work correctly.</p>
<p>If <i>-D</i> is specified, all double quoted strings that are preceded by $ are output. These are the messages that need to be translated to locale specific versions for internationalization.</p>
<p>If <i>outfile</i> is omitted, then the results will be written to standard output. If <i>infile</i> is also omitted, the shell script will be read from standard input.</p> <h2>OPTIONS</h2>
<dl> 
<dt><i>-D</i>, <i>--dictionary</i></dt> 
<dd>Generate a list of strings that need to be placed in a message catalog for internationalization.</dd> 
<dt><i>-n</i>, <i>--noexec</i></dt> 
<dd>Displays warning messages for obsolete or non-conforming constructs.</dd> 
<dt><i>-v</i>, <i>--verbose</i></dt> 
<dd>Displays input from <i>infile</i> onto standard error as it reads it.</dd> 
<dt><i>--man</i></dt> 
<dd>Displays this man page on standard error and exits.</dd> 
<dt><i>--help</i></dt> 
<dd>Shows a short help message and exits.</dd>
</dl> <h2>EXIT STATUS</h2>
<dl> 
<dt>0</dt> 
<dd>Successful completion.</dd> 
<dt>&gt;0</dt> 
<dd>An error occurred.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ksh/">ksh</a></b>(1)</p> <h2>IMPLEMENTATION</h2>
<pre>version         shcomp (AT&amp;T Labs Research) 2012-02-29
author          David Korn &lt;dgk@research.att.com&gt;
copyright       Copyright (c) 1982-2012 AT&amp;T Intellectual Property
license         http://www.eclipse.org/org/documents/epl-v10.html</pre>
