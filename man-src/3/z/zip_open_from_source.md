---
title: "zip_open_from_source(3)"
name: "zip_open_from_source"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_open_from_source/"
description: "zip_open, zip_open_from_source – open zip archive"
---

<p><code>zip_open</code>, <code>zip_open_from_source</code> – open zip archive</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_t *
zip_open(const char *path, int flags, int *errorp);
zip_t *
zip_open_from_source(zip_source_t *zs, int flags, zip_error_t *ze);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_open</code>() function opens the zip archive specified by <var>path</var> and returns a pointer to a <var>struct zip</var>, used to manipulate the archive. The <var>flags</var> are specified by <i>or</i>'ing the following values, or 0 for none of them.</p> <dl> 
<dt><code>ZIP_CHECKCONS</code></dt> 
<dd>Perform additional stricter consistency checks on the archive, and error if they fail.</dd> 
<dt><code>ZIP_CREATE</code></dt> 
<dd>Create the archive if it does not exist.</dd> 
<dt><code>ZIP_EXCL</code></dt> 
<dd>Error if archive already exists.</dd> 
<dt><code>ZIP_TRUNCATE</code></dt> 
<dd>If archive exists, ignore its current contents. In other words, handle it the same way as an empty archive.</dd> 
<dt><code>ZIP_RDONLY</code></dt> 
<dd>Open archive in read-only mode.</dd>
</dl> <p>If an error occurs and <var>errorp</var> is non-<code>NULL</code>, it will be set to the corresponding error code.</p>
<p>The <code>zip_open_from_source</code>() function opens a zip archive encapsulated by the zip_source <var>zs</var> using the provided <var>flags</var>. In case of error, the zip_error <var>ze</var> is filled in.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>zip_open</code>() and <code>zip_open_from_source</code>() return a <var>struct zip</var> pointer. Otherwise, <code>NULL</code> is returned and <code>zip_open</code>() sets <var>*errorp</var> to indicate the error, while <code>zip_open_from</code>(<var>source</var>) sets <var>ze</var> to indicate the error.</p> <h2>EXAMPLES</h2>
<p>Here's an example of how you could report errors during <code>zip_open</code>:</p> <pre>    zip_t *za;
    int err;

    if ((za = zip_open(name, 0, &amp;err)) == NULL) {
        zip_error_t error;
        zip_error_init_with_code(&amp;error, err);
        fprintf(stderr, &quot;%s: cannot open zip archive '%s': %s\n&quot;,
	        progname, name, zip_error_strerror(&amp;error));
        zip_error_fini(&amp;error);
        return -1;
    }</pre> <h2>ERRORS</h2>
<p>The archive specified by <var>path</var> is opened unless:</p>
<dl> 
<dt>[<code>ZIP_ER_EXISTS</code>]</dt> 
<dd>The file specified by <var>path</var> exists and <code>ZIP_EXCL</code> is set.</dd> 
<dt>[<code>ZIP_ER_INCONS</code>]</dt> 
<dd>Inconsistencies were found in the file specified by <var>path</var>. This error is often caused by specifying <code>ZIP_CHECKCONS</code> but can also happen without it.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>The <var>path</var> argument is <code>NULL</code>.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_NOENT</code>]</dt> 
<dd>The file specified by <var>path</var> does not exist and <code>ZIP_CREATE</code> is not set.</dd> 
<dt>[<code>ZIP_ER_NOZIP</code>]</dt> 
<dd>The file specified by <var>path</var> is not a zip archive.</dd> 
<dt>[<code>ZIP_ER_OPEN</code>]</dt> 
<dd>The file specified by <var>path</var> could not be opened.</dd> 
<dt>[<code>ZIP_ER_READ</code>]</dt> 
<dd>A read error occurred; see <var>errno</var> for details.</dd> 
<dt>[<code>ZIP_ER_SEEK</code>]</dt> 
<dd>The file specified by <var>path</var> does not allow seeks.</dd>
</dl><p>For newly created archives, <code>zip_open</code>() does not try to create the file; this is done when calling zip_close(3) and any errors, like missing write permissions, will be reported then.</p><h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3), zip_error_strerror(3), zip_fdopen(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_open</code>() and <code>zip_open_from_source</code>() were added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
