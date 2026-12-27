---
title: "archive_write_set_passphrase(3)"
name: "archive_write_set_passphrase"
section: "3"
letter: "a"
url: "/docs/linux/man/3-archive_write_set_passphrase/"
description: "archive_write_set_passphrase, archive_write_set_passphrase_callback – functions for writing encrypted archives"
---

<p><code>archive_write_set_passphrase</code>, <code>archive_write_set_passphrase_callback</code> – functions for writing encrypted archives</p> <h2>LIBRARY</h2>
<p>Streaming Archive Library (libarchive, -larchive)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;archive.h&gt;
int
archive_write_set_passphrase(struct archive *, const char *passphrase);
int
archive_write_set_passphrase_callback(struct archive *, void *client_data, archive_passphrase_callback *);</code></pre><h2>DESCRIPTION</h2>
<dl> 
<dt><code>archive_write_set_passphrase</code>()</dt> 
<dd>Set a passphrase for writing an encrypted archive. If <var>passphrase</var> is <code>NULL</code> or empty, this function will do nothing and <code>ARCHIVE_FAILED</code> will be returned. Otherwise, <code>ARCHIVE_OK</code> will be returned.</dd> 
<dt><code>archive_write_set_passphrase_callback</code>()</dt> 
<dd>Register a callback function that will be invoked to get a passphrase for encryption if the passphrase was not set by the <code>archive_write_set_passphrase</code>() function.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-tar/">tar</a>(1), archive_write(3), archive_write_set_options(3), libarchive(3)</p>
