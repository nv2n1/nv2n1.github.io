---
title: "makewhatis(8)"
name: "makewhatis"
section: "8"
letter: "m"
url: "/docs/linux/man/8-makewhatis/"
description: "makewhatis – index UNIX manuals"
---

<p><code>makewhatis</code> – index UNIX manuals</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>makewhatis</code></td> <td>[<code>-aDnpQ</code>] [<code>-T</code> <code>utf8</code>] [<code>-C</code> <var>file</var>]</td> </tr>
</table><table> <tr> <td><code>makewhatis</code></td> <td>[<code>-aDnpQ</code>] [<code>-T</code> <code>utf8</code>] <var>dir ...</var></td> </tr>
</table><table> <tr> <td><code>makewhatis</code></td> <td>[<code>-DnpQ</code>] [<code>-T</code> <code>utf8</code>] <code>-d</code> <var>dir</var> [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>makewhatis</code></td> <td>[<code>-Dnp</code>] [<code>-T</code> <code>utf8</code>] <code>-u</code> <var>dir</var> [<var>file ...</var>]</td> </tr>
</table><table> <tr> <td><code>makewhatis</code></td> <td>[<code>-DQ</code>] <code>-t</code> <var>file ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>makewhatis</code> utility extracts keywords from UNIX manuals and indexes them in a database for fast retrieval by <a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/1-whatis/">whatis</a>(1), and <a href="/docs/linux/man/1-man/">man</a>(1)'s <code>-k</code> option.</p>
<p>By default, <code>makewhatis</code> creates a database in each <var>dir</var> using the files <b>man</b><var>section</var><code>/</code>[<var>arch</var><code>/</code>]<var>title</var>.<var>section</var> and <b>cat</b><var>section</var><code>/</code>[<var>arch</var><code>/</code>]<var>title</var>.<b>0</b> in that directory. Existing databases are replaced. If a directory contains no manual pages, no database is created in that directory. If <var>dir</var> is not provided, <code>makewhatis</code> uses the default paths stipulated by man.conf(5).</p>
<p>The arguments are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Use all directories and files found below <var>dir ...</var>.</dd> 
<dt><code>-C</code> <var>file</var></dt> 
<dd>Specify an alternative configuration <var>file</var> in man.conf(5) format.</dd> 
<dt><code>-D</code></dt> 
<dd>Display all files added or removed to the index. With a second <code>-D</code>, also show all keywords added for each file.</dd> 
<dt><code>-d</code> <var>dir</var></dt> 
<dd>Merge (remove and re-add) <var>file ...</var> to the database in <var>dir</var>.</dd> 
<dt><code>-n</code></dt> 
<dd>Do not create or modify any database; scan and parse only, and print manual page names and descriptions to standard output.</dd> 
<dt><code>-p</code></dt> 
<dd>Print warnings about potential problems with manual pages to the standard error output.</dd> 
<dt><code>-Q</code></dt> 
<dd>Quickly build reduced-size databases by reading only the NAME sections of manuals. The resulting databases will usually contain names and descriptions only.</dd> 
<dt><code>-T</code> <code>utf8</code></dt> 
<dd>Use UTF-8 encoding instead of ASCII for strings stored in the databases.</dd> 
<dt><code>-t</code> <var>file ...</var></dt> 
<dd>Check the given <var>files</var> for potential problems. Implies <code>-a</code>, <code>-n</code>, and <code>-p</code>. All diagnostic messages are printed to the standard output; the standard error output is not used.</dd> 
<dt><code>-u</code> <var>dir</var></dt> 
<dd>Remove <var>file ...</var> from the database in <var>dir</var>. If that causes the database to become empty, also delete the database file.</dd>
</dl>
<p>If fatal parse errors are encountered while parsing, the offending file is printed to stderr, omitted from the index, and the parse continues with the next input file.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MANPATH</code></dt> 
<dd>A colon-separated list of directories to create databases in. Ignored if a <var>dir</var> argument or the <code>-t</code> option is specified.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>mandoc.db</dt> 
<dd>A database of manpages relative to the directory of the file. This file is portable across architectures and systems, so long as the manpage hierarchy it indexes does not change.</dd> 
<dt>/etc/man.conf</dt> 
<dd>The default <a href="/docs/linux/man/1-man/">man</a>(1) configuration file.</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>makewhatis</code> utility exits with one of the following values:</p>

<dl> 
<dt>0</dt> 
<dd>No errors occurred.</dd> 
<dt>5</dt> 
<dd>Invalid command line arguments were specified. No input files have been read.</dd> 
<dt>6</dt> 
<dd>An operating system error occurred, for example memory exhaustion or an error accessing input files. Such errors cause <code>makewhatis</code> to exit at once, possibly in the middle of parsing or formatting a file. The output databases are corrupt and should be removed.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/1-man/">man</a>(1), <a href="/docs/linux/man/1-whatis/">whatis</a>(1), man.conf(5)</p> <h2>HISTORY</h2>
<p>A <code>makewhatis</code> utility first appeared in 2BSD. It was rewritten in <a href="/docs/linux/man/1-perl/">perl</a>(1) for OpenBSD 2.7 and in C for OpenBSD 5.6.</p>
<p>The <var>dir</var> argument first appeared in NetBSD 1.0; the options <code>-dpt</code> in OpenBSD 2.7; the option <code>-u</code> in OpenBSD 3.4; and the options <code>-aCDnQT</code> in OpenBSD 5.6.</p> <h2>AUTHORS</h2>
<p>Bill Joy wrote the original BSD <code>makewhatis</code> in February 1979, Marc Espie started the Perl version in 2000, and the current version of <code>makewhatis</code> was written by Kristaps Dzonsons &lt;<a href="mailto:kristaps@bsd.lv">kristaps@bsd.lv</a>&gt; and Ingo Schwarze &lt;<a href="mailto:schwarze@openbsd.org">schwarze@openbsd.org</a>&gt;.</p>
