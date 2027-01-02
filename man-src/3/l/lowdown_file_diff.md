---
title: "lowdown_file_diff(3)"
name: "lowdown_file_diff"
section: "3"
letter: "l"
url: "/docs/linux/man/3-lowdown_file_diff/"
description: "lowdown_file_diff – parse and diff Markdown files into formatted output"
---

<p><code>lowdown_file_diff</code> – parse and diff Markdown files into formatted output</p> <h2>LIBRARY</h2>
<p>library “liblowdown”</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/queue.h&gt;
#include &lt;stdio.h&gt;
#include &lt;lowdown.h&gt;
int
lowdown_file_diff(const struct lowdown_opts *opts, FILE *fnew, FILE *fold, char **ret, size_t *retsz);</code></pre><h2>DESCRIPTION</h2>
<p>Parses lowdown(5) file streams <var>fnew</var> and <var>fold</var> and produces an edit script in <var>ret</var> of size <var>retsz</var> according to configurations <var>opts</var>. The output format is specified by <var>opts-&gt;type</var>.</p>
<p>On success, the caller is responsible for freeing <var>ret</var>.</p> <h2>RETURN VALUES</h2>
<p>Returns zero on failure, non-zero on success. Failure occurs when the file read failed or on memory exhaustion. On failure, the contents of <var>ret</var> and <var>retsz</var> are undefined.</p> <h2>SEE ALSO</h2>
<p>lowdown(3)</p>
