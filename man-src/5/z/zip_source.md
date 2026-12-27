---
title: "zip_source(5)"
name: "zip_source"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zip_source/"
description: "zip_source – zip data source structure"
---

<p><code>zip_source</code> – zip data source structure</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *source;</code></pre><h2>DESCRIPTION</h2>
<p>A <var>zip_source_t</var> represents a data source (or destination when used for writing). libzip(3) uses it for adding or replacing file contents for a file in a zip archive. If the source supports seeking, it can also be used to open zip archives from.</p>
<p>Data can come from a file on disk (zip_source_file(3), zip_source_file_create(3), zip_source_filep(3), or zip_source_filep_create(3)), memory (zip_source_buffer(3), zip_source_buffer_create(3), zip_source_buffer_fragment(3), or zip_source_buffer_fragment_create(3)), a file inside an archive (zip_source_zip(3)), or provided via a callback function (zip_source_function(3) or zip_source_function_create(3)). zip_source_window(3) or zip_source_window_create(3) can be used restrict access to a part of the contained data.</p>
<p>It can also be used as a filter to process the data provided by an underlying <var>zip_source_t</var> (e.g., to compress it or compute a checksum), created with zip_source_layered(3) or zip_source_layered_create(3)).</p>
<p>Sources are freed with zip_source_free(3).</p>
<p>Sources must support reading, and can optionally support seeking and writing.</p>
<p><var>zip_source_t</var> is reference counted, and created with a reference count of 1. zip_open_from_source(3), zip_file_add(3), and zip_file_replace(3) will take ownership of the passed source (decrement the reference count when they are done using it), so zip_source_free(3) only needs to be called when these functions return an error. The underlying data (file or buffer) must remain valid until the archive is closed. Use zip_source_keep(3) to increase the reference count, for example if you need the source after zip_close(3).</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_source_buffer(3), zip_source_file(3), zip_source_filep(3), zip_source_free(3), zip_source_function(3), zip_source_keep(3), zip_source_window(3), zip_source_zip(3)</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
