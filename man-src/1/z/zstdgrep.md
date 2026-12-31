---

title: "zstdgrep(1)"
name: "zstdgrep"
section: "1"
letter: "z"
url: "/docs/linux/man/1-zstdgrep/"
description: "zstdgrep – print lines matching a pattern in zstandard-compressed files"
---

<p><b>zstdgrep</b> - print lines matching a pattern in zstandard-compressed files</p> <h2>SYNOPSIS</h2>
<pre><code>zstdgrep [grep-flags] [--] pattern [files ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>zstdgrep</b> runs <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1) on files, or <b>stdin</b> if no files argument is given, after decompressing them with <b><a href="/docs/linux/man/1-zstdcat/">zstdcat</a></b>(1).</p>
<p>The <i>grep-flags</i> and <i>pattern</i> arguments are passed on to <b><a href="/docs/linux/man/1-grep/">grep</a></b>(1). If an <b>-e</b> flag is found in the <i>grep-flags</i>, <b>zstdgrep</b> will not look for a <i>pattern</i> argument.</p>
<p>Note that modern <b>grep</b> alternatives such as <b>ripgrep</b> (<b><a href="/docs/linux/man/1-rg/">rg</a></b>(1)) support <b>zstd</b>-compressed files out of the box, and can prove better alternatives than <b>zstdgrep</b> notably for unsupported complex pattern searches. Note though that such alternatives may also feature some minor command line differences.</p> <h2>EXIT STATUS</h2>
<p>In case of missing arguments or missing pattern, 1 will be returned, otherwise 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-zstd/">zstd</a></b>(1)</p> <h2>AUTHORS</h2>
<p>Thomas Klausner <i>wiz@NetBSD.org</i></p>
