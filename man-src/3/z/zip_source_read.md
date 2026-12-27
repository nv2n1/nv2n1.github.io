---
title: "zip_source_read(3)"
name: "zip_source_read"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_read/"
description: "zip_source_read – read data from zip source"
---

<p><code>zip_source_read</code> – read data from zip source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_int64_t
zip_source_read(zip_source_t *source, void *data, zip_uint64_t len);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_source_read</code>() reads up to <var>len</var> bytes of data from <var>source</var> at the current read offset into the buffer <var>data</var>.</p>
<p>The zip source <var>source</var> has to be opened for reading by calling zip_source_open(3) first.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion the number of bytes read is returned. When <code>zip_source_read</code>() is called after reaching the end of the file, 0 is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_seek(3), zip_source_tell(3), zip_source_write(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_read</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
