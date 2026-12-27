---
title: "bson_reader_reset(3)"
name: "bson_reader_reset"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_reset/"
description: "bson_reader_reset – Seeks to the beginning of the underlying buffer."
---

<pre><code>void
bson_reader_reset (bson_reader_t *reader);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>reader</b>: A bson_reader_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Seeks to the beginning of the underlying buffer. Valid only for a reader created from a buffer with bson_reader_new_from_data(), not one created from a file, file descriptor, or handle.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
