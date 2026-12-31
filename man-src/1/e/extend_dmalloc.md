---

title: "extend_dmalloc(1)"
name: "extend_dmalloc"
section: "1"
letter: "e"
url: "/docs/linux/man/1-extend_dmalloc/"
description: "extend_dmalloc – Analyze return-addresses from dmalloc logfiles."
---

<p>extend_dmalloc – Analyze return-addresses from dmalloc logfiles.</p> <h2>SYNOPSIS</h2>
<pre><code>extend_dmalloc [dmalloc-log binary]</code></pre><h2>DESCRIPTION</h2>
<p><b>extend_dmalloc</b> will run <b><a href="/docs/linux/man/1-gdb/">gdb</a></b>(1) to get information on the return-addresses from a <b>dmalloc</b>(1) logfile. Specifically it will examine any ra= lines and try to get the corresponding line numbers</p>
<p>The argument <b></b><b>binary</b> must be the binary that generated the log dmalloc-log.</p>
<p>This utility is part of the KDE Software Development Kit.</p> <h2>NOTES</h2>
<p>You may wish to direct the output from <b>extend_dmalloc</b> to a file, since otherwise <b>gdb</b> seems to prompt for a return as if you are at the end of a page.</p> <h2>AUTHOR</h2>
<p><b>Ben Burton</b> &lt;bab@debian.org&gt;</p>
<p>Author.</p>
