---
title: "zip_source_window_create(3)"
name: "zip_source_window_create"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_window_create/"
description: "zip_source_window_create – create zip data source overlay"
---

<p><code>zip_source_window_create</code> – create zip data source overlay</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_source_t *
zip_source_window_create(zip_source_t *source, zip_uint64_t start, zip_int64_t len, zip_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_source_window_create</code>() function create a zip source from an underlying zip source, restricting access to a particular window starting at byte <var>start</var> and having size <var>len</var>. If <var>len</var> is -1, the window spans to the end of the underlying source.</p>
<p><code>zip_source_window</code>() and <code>zip_source_window_create</code>() don't take ownership of <var>source</var>. The caller is responsible for freeing it. (This is different to other layered sources.)</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion, the created source is returned. Otherwise, <code>NULL</code> is returned and the error code in <var>error</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_source_window_create</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>src</var> is <code>NULL</code>; there is an integer overflow adding <var>start</var> and <var>len</var>; or <var>len</var> is less than -1.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_window_create</code>() was added in libzip 1.8.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
