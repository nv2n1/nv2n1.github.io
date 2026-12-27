---
title: "zip_source_layered_create(3)"
name: "zip_source_layered_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_layered_create/"
description: "zip_source_layered, zip_source_layered_create – create layered data source from function"
---

<p><code>zip_source_layered</code>, <code>zip_source_layered_create</code> – create layered data source from function</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_layered(zip_t *archive, zip_source_t *source, zip_source_layered_callback fn, void *userdata);
zip_source_t *
zip_source_layered_create(zip_source_t *source, zip_source_layered_callback fn, void *userdata, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_layered</code>() and <code>zip_source_layered_create</code>() create a layered zip source from the user-provided function <var>fn</var>, which must be of the following type:</p>
<p><var>typedef zip_int64_t</var> <code>(*p_source_layered_callback)</code>(<var>zip_source_t *source</var>, <var>void *userdata</var>, <var>void *data</var>, <var>zip_uint64_t length</var>, <var>zip_source_cmd_t cmd</var>);</p>
<p><var>archive</var> or <var>error</var> are used for reporting errors and can be <code>NULL</code>.</p>
<p>When called by the library, the first argument is the <var>source</var> of the lower layer, the second argument is the <var>userdata</var> argument supplied to the function. The next two arguments are a buffer <var>data</var> of size <var>length</var> when data is passed in or expected to be returned, or else <code>NULL</code> and 0. The last argument, <var>cmd</var>, specifies which action the function should perform.</p>
<p>See zip_source_function(3) for a description of the commands.</p>
<p>A layered source transforms the data or metadata of the source below in some way. Layered sources can't support writing and are not sufficient to cleanly add support for additional compression or encryption methods. This may be revised in a later release of libzip.</p>
<p>On success, the layered source takes ownership of <var>source</var>. The caller should not free it.</p>
<p>The interaction with the lower layer depends on the command:</p> <h3><code>ZIP_SOURCE_ACCEPT_EMPTY</code></h3>
<p>If the layered source supports this command, the lower layer is not called automatically. Otherwise, the return value of the lower source is used.</p> <h3><code>ZIP_SOURCE_CLOSE</code></h3>
<p>The lower layer is closed after the callback returns.</p> <h3><code>ZIP_SOURCE_ERROR</code></h3>
<p>The lower layer is not called automatically. If you need to retrieve error information from the lower layer, use zip_error_set_from_source(3) or zip_source_pass_to_lower_layer(3).</p> <h3><code>ZIP_SOURCE_FREE</code></h3>
<p>The lower layer is freed after the callback returns.</p> <h3><code>ZIP_SOURCE_GET_FILE_ATTRIBUTES</code></h3>
<p>The attributes of the lower layer are merged with the attributes returned by the callback: information set by the callback wins over the lower layer, with the following exceptions: the higher <var>version_needed</var> is used, and <var>general_purpose_bit_flags</var> are only overwritten if the corresponding bit is set in <var>general_purpose_bit_mask</var>.</p> <h3><code>ZIP_SOURCE_OPEN</code></h3>
<p>The lower layer is opened before the callback is called.</p> <h3><code>ZIP_SOURCE_READ</code></h3>
<p>The lower layer is not called automatically.</p> <h3><code>ZIP_SOURCE_SEEK</code></h3>
<p>The lower layer is not called automatically.</p> <h3><code>ZIP_SOURCE_STAT</code></h3>
<p><var>data</var> contains the stat information from the lower layer when the callback is called.</p> <h3><code>ZIP_SOURCE_SUPPORTS</code></h3>
<p><var>data</var> contains the bitmap of commands supported by the lower layer when the callback is called. Since layered sources can't support writing, all commands related to writing are stripped from the returned support bitmap.</p> <h3><code>ZIP_SOURCE_TELL</code></h3>
<p>The lower layer is not called automatically.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error (unless it is <code>NULL</code>).</p> <h2>ERRORS</h2>
<p><code>zip_source_layered</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_attributes_init(3), zip_file_replace(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5), zip_source_function(3), zip_source_pass_to_lower_layer(3)</p> <h2>HISTORY</h2>
<p><code>zip_source_layered</code>() and <code>zip_source_layered_create</code>() were added in libzip 1.10.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
