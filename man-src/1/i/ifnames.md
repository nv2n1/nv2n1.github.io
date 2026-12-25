---

title: "ifnames(1)"
name: "ifnames"
section: "1"
letter: "i"
url: "/docs/linux/man/1-ifnames/"
description: "ifnames – Extract CPP conditionals from a set of files"
---

<p>ifnames – Extract CPP conditionals from a set of files</p> <h2>SYNOPSIS</h2>
<pre><code>ifnames [OPTION]... [FILE]...</code></pre><h2>DESCRIPTION</h2>
<p>Scan all of the C source FILES (or the standard input, if none are given) and write to the standard output a sorted list of all the identifiers that appear in those files in '#if', '#ifdef', '#ifndef', '#elif', '#elifdef', or '#elifndef' directives. Print each identifier on a line, followed by a space-separated list of the files in which that identifier occurs.</p>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>print this help, then exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version number, then exit</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by David J. MacKenzie and Paul Eggert.</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to <a href="mailto:bug-autoconf@gnu.org">bug-autoconf@gnu.org</a>, or via Savannah: <a href="https://savannah.gnu.org/support/?group=autoconf">https://savannah.gnu.org/support/?group=autoconf</a>.</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2026 Free Software Foundation, Inc. License GPLv3+/Autoconf: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt;, &lt;https://gnu.org/licenses/exceptions.html&gt; <br/> This is free software: you are free to change and redistribute it. There is NO WARRANTY, to the extent permitted by law.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-autoconf/">autoconf</a></b>(1), <b><a href="/docs/linux/man/1-automake/">automake</a></b>(1), <b><a href="/docs/linux/man/1-autoreconf/">autoreconf</a></b>(1), <b><a href="/docs/linux/man/1-autoupdate/">autoupdate</a></b>(1), <b><a href="/docs/linux/man/1-autoheader/">autoheader</a></b>(1), <b><a href="/docs/linux/man/1-autoscan/">autoscan</a></b>(1), <b>config.guess</b>(1), <b>config.sub</b>(1), <b><a href="/docs/linux/man/1-ifnames/">ifnames</a></b>(1), <b><a href="/docs/linux/man/1-libtool/">libtool</a></b>(1).</p>
<p>The full documentation for Autoconf is maintained as a Texinfo manual. To read the manual locally, use the command</p>
<dl> 
 
<dd><b>info autoconf</b></dd>
</dl>
<p>You can also consult the Web version of the manual at <a href="https://gnu.org/software/autoconf/manual/">https://gnu.org/software/autoconf/manual/</a>.</p>
