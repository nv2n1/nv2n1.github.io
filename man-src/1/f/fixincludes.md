---

title: "fixincludes(1)"
name: "fixincludes"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fixincludes/"
description: "fixincludes – Reduce the number of #includes in KDE source files"
---

<p> fixincludes &#8211; Reduce the number of #includes in KDE source files </p>
<h2>SYNOPSIS</h2>
<dl>
<dt> <code>fixincludes</code> [<code>-v, --verbose</code>] [<code>-e, --experimental</code>] [<code>-m, --modify</code>] [<i>file</i>] [<code>--help</code>]</dt></dl>
<h2>DESCRIPTION</h2>
<p> <code>fixincludes</code></p>
<dd>tries to reduce the number of #includes in C++ source files. Much of it&#8217;s processing is specific to KDE sources and so it might not work so well with sources for non-KDE applications. </dd>
<p> The following problems are identified by <code>fixincludes</code>: </p>
<dl>
<dd> &bull; Including headers that are no longer supported but which exist for compatibility with older Qt/KDE versions;</dd></dl>
<dl>
<dd> &bull; Including the same file multiple times.</dd></dl>
<p> There is also an experimental mode which tries removing each #include one at a time (with a few exceptions) to see whether the source still compiles. Note that this experimental mode will modify the original sources. </p>
<p> By default the sources will not be modified; the identified problems will simply be written to standard output. </p>
<p> The list of C++ sources to examine should be given on the command-line. If no files are given, all C++ sources in or beneath the current directory will be examined (with the exception of directories whose Makefile.am contains <code>-UQT_NO_COMPAT</code> or <code>-UKDE_NO_COMPAT</code>) </p>
<p> This utility is part of the KDE Software Development Kit.</p>
<h2>OPTIONS</h2>
<p> <code>-v, --verbose</code></p>
<dl>
<dd> Verbose mode. Additional debugging output is written to standard output.</dd></dl>
<p> <code>-e, --experimental</code></p>
<dl>
<dd> Experimental mode, as described above in detail. Note that this option implies <code>--modify</code>.</dd></dl>
<p> <code>-m, --modify</code></p>
<dl>
<dd> As well as writing messages to standard output, actually modify the original sources to fix any problems that were found.</dd></dl>
<h2>AUTHORS</h2>
<p> <code>fixincludes</code> was written by Dirk Mueller &lt;mueller [at] kde.org&gt;.</p>
<h2>AUTHOR</h2>
<p> <code>Ben Burton</code> &lt;bab [at] debian.org&gt;</p>
<dl>
<dd> Author.</dd></dl>
