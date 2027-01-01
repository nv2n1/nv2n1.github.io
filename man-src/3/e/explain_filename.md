---
title: "explain_filename(3)"
name: "explain_filename"
section: "3"
letter: "e"
url: "/docs/linux/man/3-explain_filename/"
description: "explain_filename_from_fildes – obtain filename from file descriptor"
---

<p>explain_filename_from_fildes – obtain filename from file descriptor</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libexplain/filename.h&gt;
int explain_filename_from_fildes(int fildes, char *data, size_t data_size);
int explain_filename_from_stream(FILE *stream, char *data, size_t data_size);</code></pre><h2>DESCRIPTION</h2>
<p>The <i>explain_filename_from_fildes</i> function may be used to obtain the name of the file associated with the file descriptor.</p>
<p>The <i>explain_filename_from_stream</i> function may be used to obtain the name of the file associated with a file stream.</p>
<p>The filename is returned in the array pointed to by <i>data</i>. The filename will always be NUL terminated. If the returned filename is longer than <i>data_size</i>, it will be silently truncated; a size of at least (PATH_MAX + 1) is suggested.</p>
<p>On success, returns zero. If the file name cannot be determined, returns -1 (but does <b>not</b> set <i>errno</i>.)</p> <h2>COPYRIGHT</h2>
<p>libexplain version 1.4 <br/> Copyright (C) 2012 Peter Miller</p> <h2>AUTHOR</h2>
<p>Written by Peter Miller &lt;pmiller@opensource.org.au&gt;</p>
