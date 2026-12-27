---
title: "zip_source_buffer_fragment_create(3)"
name: "zip_source_buffer_fragment_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_buffer_fragment_create/"
description: "zip_source_buffer_fragment, zip_source_buffer_fragment_create – create zip data source from multiple buffer"
---

<p><code>zip_source_buffer_fragment</code>, <code>zip_source_buffer_fragment_create</code> – create zip data source from multiple buffer</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_buffer_fragment(zip_t *archive, zip_buffer_fragment_t *fragments, zip_uint64_t nfragments, int freep);
zip_source_t *
zip_source_buffer_fragment_create(zip_buffer_fragment_t *fragments, zip_uint64_t nfragments, int freep, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The functions <code>zip_source_buffer_fragment</code>() and <code>zip_source_buffer_fragment_create</code>() create a zip source from the data in <var>fragments</var>. <var>nfragments</var> specifies the number of fragments. If <var>freep</var> is non-zero, the data will be freed when it is no longer needed.</p> <pre>struct zip_stat {
    zip_uint8_t *data;    /* pointer to the actual data */
    zip_uint64_t length;  /* length of this fragment */
};</pre> <p>The data <var>fragments</var> point to must remain valid for the lifetime of the created source. <var>fragments</var> itself can be discarded once the source is created.</p>
<p>The source can be used to open a zip archive from.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>archive</var> or <var>error</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_source_buffer</code>() and <code>zip_source_buffer_create</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>nfragments</var> is greater than zero and <var>fragments</var> is <code>NULL</code>.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_add(3), zip_file_replace(3), zip_open_from_source(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_buffer_fragment</code>() and <code>zip_source_buffer_fragment_create</code>() were added in libzip 1.4.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
