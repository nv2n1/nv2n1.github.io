---
title: "archive_read_new(3)"
name: "archive_read_new"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_read_new/"
description: "archive_read_new – functions for reading streaming archives"
---

<p><code>archive_read_new</code> – functions for reading streaming archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
struct archive *
archive_read_new(void);</code></pre><h2>DESCRIPTION</h2>
<p>Allocates and initializes a struct archive object suitable for reading from an archive. <code>NULL</code> is returned on error.</p>
<p>A complete description of the struct archive object can be found in the overview manual page for libarchive(3).</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_read_data(3), archive_read_filter(3), archive_read_format(3), archive_read_set_options(3), archive_util(3), libarchive(3), <a href="/docs/linux/man/5-tar/">tar</a>(5)</p>
