---
title: "mman(1)"
name: "mman"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mman/"
description: "man – display manual pages"
---

<p><code>man</code> – display manual pages</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>man</code></td> <td>[<code>-acfhklw</code>] [<code>-C</code> <var>file</var>] [<code>-M</code> <var>path</var>] [<code>-m</code> <var>path</var>] [<code>-S</code> <var>subsection</var>] [[<code>-s</code>] <var>section</var>] <var>name ...</var></td> </tr>
</table><h2>DESCRIPTION</h2>
<p>The <code>man</code> utility displays the manual page entitled <var>name</var>. Pages may be selected according to a specific category (<var>section</var>) or machine architecture (<var>subsection</var>).</p>
<p>The options are as follows:</p>
<dl> 
<dt><code>-a</code></dt> 
<dd>Display all matching manual pages.</dd> 
<dt><code>-C</code> <var>file</var></dt> 
<dd>Use the specified <var>file</var> instead of the default configuration file. This permits users to configure their own manual environment. See man.conf(5) for a description of the contents of this file.</dd> 
<dt><code>-c</code></dt> 
<dd>Copy the manual page to the standard output instead of using <a href="/docs/linux/man/1-less/">less</a>(1) to paginate it. This is done by default if the standard output is not a terminal device. <p>When using <code>-c</code>, most terminal devices are unable to show the markup. To print the output of <code>man</code> to the terminal with markup but without using a pager, pipe it to <a href="/docs/linux/man/1-ul/">ul</a>(1). To remove the markup, pipe the output to <a href="/docs/linux/man/1-col/">col</a>(1) <code>-b</code> instead.</p> </dd> 
<dt><code>-f</code></dt> 
<dd>A synonym for <a href="/docs/linux/man/1-whatis/">whatis</a>(1). It searches for <var>name</var> in manual page names and displays the header lines from all matching pages. The search is case insensitive and matches whole words only.</dd> 
<dt><code>-h</code></dt> 
<dd>Display only the SYNOPSIS lines of the requested manual pages. Implies <code>-a</code> and <code>-c</code>.</dd> 
<dt><code>-k</code></dt> 
<dd>A synonym for <a href="/docs/linux/man/1-apropos/">apropos</a>(1). Instead of <var>name</var>, an expression can be provided using the syntax described in the <a href="/docs/linux/man/1-apropos/">apropos</a>(1) manual. By default, it displays the header lines of all matching pages.</dd> 
<dt><code>-l</code></dt> 
<dd>A synonym for <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). The <var>name</var> arguments are interpreted as filenames. No search is done and <var>file</var>, <var>path</var>, <var>section</var>, <var>subsection</var>, and <code>-w</code> are ignored. This option implies <code>-a</code>.</dd> 
<dt><code>-M</code> <var>path</var></dt> 
<dd>Override the list of directories to search for manual pages. The supplied <var>path</var> must be a colon (‘<code>:</code>’) separated list of directories. This option also overrides the environment variable <code>MANPATH</code> and any directories specified in the man.conf(5) file.</dd> 
<dt><code>-m</code> <var>path</var></dt> 
<dd>Augment the list of directories to search for manual pages. The supplied <var>path</var> must be a colon (‘<code>:</code>’) separated list of directories. These directories will be searched before those specified using the <code>-M</code> option, the <code>MANPATH</code> environment variable, the man.conf(5) file, or the default directories.</dd> 
<dt><code>-S</code> <var>subsection</var></dt> 
<dd>Only show pages for the specified machine(1) architecture. <var>subsection</var> is case insensitive. <p>By default manual pages for all architectures are installed. Therefore this option can be used to view pages for one architecture whilst using another.</p> <p>This option overrides the <code>MACHINE</code> environment variable.</p> </dd> 
<dt>[<code>-s</code>] <var>section</var></dt> 
<dd>Only select manuals from the specified <var>section</var>. The currently available sections are:  <dl> 
<dt>1</dt> 
<dd>General commands (tools and utilities).</dd> 
<dt>2</dt> 
<dd>System calls and error numbers.</dd> 
<dt>3</dt> 
<dd>Library functions.</dd> 
<dt>3p</dt> 
<dd><a href="/docs/linux/man/1-perl/">perl</a>(1) programmer's reference guide.</dd> 
<dt>4</dt> 
<dd>Device drivers.</dd> 
<dt>5</dt> 
<dd>File formats.</dd> 
<dt>6</dt> 
<dd>Games.</dd> 
<dt>7</dt> 
<dd>Miscellaneous information.</dd> 
<dt>8</dt> 
<dd>System maintenance and operation commands.</dd> 
<dt>9</dt> 
<dd>Kernel internals.</dd> </dl> </dd> 
<dt><code>-w</code></dt> 
<dd>List the pathnames of all matching manual pages instead of displaying any of them. If no <var>name</var> is given, list the directories that would be searched.</dd>
</dl>
<p>The options <code>-IKOTW</code> are also supported and are documented in <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1). The options <code>-fkl</code> are mutually exclusive and override each other.</p>
<p>The search starts with the <code>-m</code> argument if provided, then continues with the <code>-M</code> argument, the <code>MANPATH</code> variable, the <code>manpath</code> entries in the man.conf(5) file, or with /usr/share/man:/usr/X11R6/man:/usr/local/man by default. Within each of these, directories are searched in the order provided. Within each directory, the search proceeds according to the following list of sections: 1, 8, 6, 2, 3, 5, 7, 4, 9, 3p. The first match found is shown.</p>
<p>The mandoc.db(5) database is used for looking up manual page entries. In cases where the database is absent, outdated, or corrupt, <code>man</code> falls back to looking for files called <var>name</var>.<var>section</var>. If both a formatted and an unformatted version of the same manual page, for example cat1/foo.0 and man1/foo.1, exist in the same directory, only the unformatted version is used. The database is kept up to date with <a href="/docs/linux/man/8-makewhatis/">makewhatis</a>(8), which is run by the weekly(8) maintenance script.</p>
<p>Guidelines for writing man pages can be found in <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7).</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>MACHINE</code></dt> 
<dd>As some manual pages are intended only for specific architectures, <code>man</code> searches any subdirectories, with the same name as the current architecture, in every directory which it searches. Machine specific areas are checked before general areas. The current machine type may be overridden by setting the environment variable <code>MACHINE</code> to the name of a specific architecture, or with the <code>-S</code> option. <code>MACHINE</code> is case insensitive.</dd> 
<dt><code>MANPAGER</code></dt> 
<dd>Any non-empty value of the environment variable <code>MANPAGER</code> is used instead of the standard pagination program, <a href="/docs/linux/man/1-less/">less</a>(1). If <a href="/docs/linux/man/1-less/">less</a>(1) is used, the interactive <code>:t</code> command can be used to go to the definitions of various terms, for example command line options, command modifiers, internal commands, environment variables, function names, preprocessor macros, errno(2) values, and some other emphasized words. Some terms may have defining text at more than one place. In that case, the <a href="/docs/linux/man/1-less/">less</a>(1) interactive commands <code>t</code> and <code>T</code> can be used to move to the next and to the previous place providing information about the term last searched for with <code>:t</code>. The <code>-O</code> <code>tag</code>[=<var>term</var>] option documented in the <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) manual opens a manual page at the definition of a specific <var>term</var> rather than at the beginning.</dd> 
<dt><code>MANPATH</code></dt> 
<dd>Override the standard search path which is either specified in man.conf(5) or the default path. The format of <code>MANPATH</code> is a colon (‘<code>:</code>’) separated list of directories. Invalid directories are ignored. Overridden by <code>-M</code>, ignored if <code>-l</code> is specified. <p>If <code>MANPATH</code> begins with a colon, it is appended to the standard path; if it ends with a colon, it is prepended to the standard path; or if it contains two adjacent colons, the standard path is inserted between the colons.</p> </dd> 
<dt><code>PAGER</code></dt> 
<dd>Specifies the pagination program to use when <code>MANPAGER</code> is not defined. If neither PAGER nor MANPAGER is defined, <a href="/docs/linux/man/1-less/">less</a>(1) is used.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/man.conf</dt> 
<dd>default <code>man</code> configuration file</dd>
</dl> <h2>EXIT STATUS</h2>
<p>The <code>man</code> utility exits 0 on success, and &gt;0 if an error occurs. See <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1) for details.</p> <h2>EXAMPLES</h2>
<p>Format a page for pasting extracts into an email message — avoid printing any UTF-8 characters, reduce the width to ease quoting in replies, and remove markup:</p>

<p><code>$ man -T ascii -O width=65 pledge | col -b</code></p>
<p>Read a typeset page in a PDF viewer:</p>

<p><code>$ MANPAGER=mupdf man -T pdf lpd</code></p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-apropos/">apropos</a>(1), <a href="/docs/linux/man/1-col/">col</a>(1), <a href="/docs/linux/man/1-mandoc/">mandoc</a>(1), <a href="/docs/linux/man/1-ul/">ul</a>(1), <a href="/docs/linux/man/1-whereis/">whereis</a>(1), man.conf(5), <a href="/docs/linux/man/7-mdoc/">mdoc</a>(7)</p> <h2>STANDARDS</h2>
<p>The <code>man</code> utility is compliant with the IEEE Std 1003.1-2008 (“POSIX.1”) specification.</p>
<p>The flags [<code>-aCcfhIKlMmOSsTWw</code>], as well as the environment variables <code>MACHINE</code>, <code>MANPAGER</code>, and <code>MANPATH</code>, are extensions to that specification.</p> <h2>HISTORY</h2>
<p>A <code>man</code> command first appeared in Version 2 AT&amp;T UNIX.</p>
<p>The <code>-w</code> option first appeared in Version 7 AT&amp;T UNIX; <code>-f</code> and <code>-k</code> in 4BSD; <code>-M</code> in 4.3BSD; <code>-a</code> in 4.3BSD-Tahoe; <code>-c</code> and <code>-m</code> in 4.3BSD-Reno; <code>-h</code> in 4.3BSD-Net/2; <code>-C</code> in NetBSD 1.0; <code>-s</code> and <code>-S</code> in OpenBSD 2.3; and <code>-I</code>, <code>-K</code>, <code>-l</code>, <code>-O</code>, and <code>-W</code> in OpenBSD 5.7. The <code>-T</code> option first appeared in AT&amp;T System III UNIX and was also added in OpenBSD 5.7.</p>
