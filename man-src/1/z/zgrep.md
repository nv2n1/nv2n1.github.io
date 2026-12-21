---

title: "zgrep(1)"
name: "zgrep"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zgrep/"
description: "zgrep – search possibly compressed files for a regular expression"
---

<p>zgrep – search possibly compressed files for a regular expression</p> <h2>SYNOPSIS</h2>
<pre><code>zgrep [ grep_options ] [ -e ]
    pattern filename...</code></pre><h2>DESCRIPTION</h2>
<p>The <b>zgrep</b> command invokes <b>grep</b> on compressed or gzipped files. All options specified are passed directly to <b>grep</b>. If no file is specified, then the standard input is decompressed if necessary and fed to grep. Otherwise the given files are uncompressed if necessary and fed to <b>grep</b>.</p>
<p>If the GREP environment variable is set, <b>zgrep</b> uses it as the <b>grep</b> program to be invoked.</p> <h2>EXIT STATUS</h2>
<p>Exit status is 0 for a match, 1 for no matches, and 2 if trouble.</p> <h2>BUGS</h2>
<p>The following <b>grep</b> options are not supported: <b>--dereference-recursive</b> (<b>-R</b>), <b>--directories</b> (<b>-d</b>), <b>--exclude</b>, <b>--exclude-from</b>, <b>--exclude-dir</b>, <b>--include</b>, <b>--null</b> (<b>-Z</b>), <b>--null-data</b> (<b>-z</b>), and <b>--recursive</b> (<b>-r</b>).</p> <h2>AUTHOR</h2>
<p>Charles Levert (charles@comm.polymtl.ca)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-grep/">grep</a></b>(1), <b><a href="/docs/linux/man/1-gzexe/">gzexe</a></b>(1), <b><a href="/docs/linux/man/1-gzip/">gzip</a></b>(1), <b><a href="/docs/linux/man/1-zdiff/">zdiff</a></b>(1), <b><a href="/docs/linux/man/1-zforce/">zforce</a></b>(1), <b><a href="/docs/linux/man/1-zmore/">zmore</a></b>(1), <b><a href="/docs/linux/man/1-znew/">znew</a></b>(1)</p>
