---
title: "s3d_open_file(3)"
name: "s3d_open_file"
section: "3"
letter: "s"
url: "/docs/linux/man/3-s3d_open_file/"
description: "s3d_open_file – copy file into memory"
---

<p>s3d_open_file – copy file into memory</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;s3d.h&gt;
int s3d_open_file(const char *fname, char **pointer);</code></pre><h2>DESCRIPTION</h2>
<p>This opens the file fname, setting *pointer to it's memory position. the function will return the size of buffer. you can free() the pointer when you're finished.</p> <h2>AUTHOR</h2>
<p><b>Simon Wunderlich</b></p>
<p>Author of s3d</p>
