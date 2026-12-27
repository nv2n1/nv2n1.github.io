---
title: "zip_fdopen(3)"
name: "zip_fdopen"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_fdopen/"
description: "zip_fdopen – open zip archive using open file descriptor"
---

<p><code>zip_fdopen</code> – open zip archive using open file descriptor</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_t *
zip_fdopen(int fd, int flags, int *errorp);</code></pre><h2>DESCRIPTION</h2>
<p>The zip archive specified by the open file descriptor <var>fd</var> is opened and a pointer to a <var>struct zip</var>, used to manipulate the archive, is returned. In contrast to zip_open(3), using <code>zip_fdopen</code> the archive can only be opened in read-only mode. The <var>fd</var> argument may not be used any longer after calling <code>zip_fdopen</code>. The <var>flags</var> are specified by <i>or</i>'ing the following values, or 0 for none of them.</p> <dl> 
<dt><code>ZIP_CHECKCONS</code></dt> 
<dd>Perform additional stricter consistency checks on the archive, and error if they fail.</dd>
</dl> <p>If an error occurs and <var>errorp</var> is non-<code>NULL</code>, it will be set to the corresponding error code.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion <code>zip_fdopen</code>() returns a <var>struct zip</var> pointer, and <var>fd</var> should not be used any longer, nor passed to <a href="/docs/linux/man/2-close/">close</a>(2). Otherwise, <code>NULL</code> is returned and <var>*errorp</var> is set to indicate the error. In the error case, <var>fd</var> remains unchanged.</p> <h2>ERRORS</h2>
<p>The file specified by <var>fd</var> is prepared for use by libzip(3) unless:</p>
<dl> 
<dt>[<code>ZIP_ER_INCONS</code>]</dt> 
<dd>Inconsistencies were found in the file specified by <var>path</var>. This error is often caused by specifying <code>ZIP_CHECKCONS</code> but can also happen without it.</dd> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd>The <var>flags</var> argument is invalid. Not all zip_open(3) flags are allowed for <code>zip_fdopen</code>, see DESCRIPTION.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_NOZIP</code>]</dt> 
<dd>The file specified by <var>fd</var> is not a zip archive.</dd> 
<dt>[<code>ZIP_ER_OPEN</code>]</dt> 
<dd>The file specified by <var>fd</var> could not be prepared for use by libzip(3).</dd> 
<dt>[<code>ZIP_ER_OPNOTSUPP</code>]</dt> 
<dd>This functionality has been disabled at compile time.</dd> 
<dt>[<code>ZIP_ER_READ</code>]</dt> 
<dd>A read error occurred; see <var>errno</var> for details.</dd> 
<dt>[<code>ZIP_ER_SEEK</code>]</dt> 
<dd>The file specified by <var>fd</var> does not allow seeks.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_close(3), zip_error_strerror(3), zip_open(3)</p> <h2>HISTORY</h2>
<p><code>zip_fdopen</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
