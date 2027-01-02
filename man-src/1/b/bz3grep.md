---
title: "bz3grep(1)"
name: "bz3grep"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bz3grep/"
description: "bz3grep – print lines matching a pattern in bzip3-compressed files"
---

<p><b>bz3grep</b> - print lines matching a pattern in bzip3-compressed files</p> <h2>SYNOPSIS</h2>
<pre><code>bz3grep [grep-flags] [--] pattern [files ...]</code></pre><h2>DESCRIPTION</h2>
<p><b>bz3grep</b> runs <b><a href="/docs/linux/man/1-grep/">grep</a>(1)</b> on files, or <b>stdin</b> if no files argument is given, after decompressing them with <b>bz3cat(1)</b>.</p>
<p>The grep-flags and pattern arguments are passed on to <b><a href="/docs/linux/man/1-grep/">grep</a>(1)</b>. If an <b>-e</b> flag is found in the <b>grep-flags</b>, <b>bz3grep</b> will not look for a pattern argument.</p> <h2>EXIT STATUS</h2>
<p>In case of missing arguments or missing pattern, 1 will be returned, otherwise 0.</p> <h2>SEE ALSO</h2>
<p><b>bzip3(1)</b></p> <h2>AUTHORS</h2>
<p>Thomas Klausner <i>wiz@NetBSD.org</i></p>
