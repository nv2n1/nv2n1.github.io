---
title: "zip_file_set_dostime(3)"
name: "zip_file_set_dostime"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_set_dostime/"
description: "zip_file_set_dostime, zip_file_set_mtime – set last modification time (mtime) for file in zip"
---

<p><code>zip_file_set_dostime</code>, <code>zip_file_set_mtime</code> – set last modification time (mtime) for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_set_dostime(zip_t *archive, zip_uint64_t index, zip_uint16_t dostime, zip_uint16_t dosdate, zip_flags_t flags);
int
zip_file_set_mtime(zip_t *archive, zip_uint64_t index, time_t mtime, zip_flags_t flags);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_set_mtime</code>() function sets the last modification time (mtime) for the file at position <var>index</var> in the zip archive to <var>mtime</var>. Currently, no support for any <var>flags</var> is implemented.</p>
<p>In the zip archive, the time and date are saved as two 16-bit integers. To set the values directly, call the <code>zip_file_set_dostime</code>() function. The values of the time bytes are defined as follows:</p> <dl> 
<dt>0-4</dt> 
<dd>seconds divided by two (1-2 = 1, 3-4 = 2, ...)</dd> 
<dt>5-10</dt> 
<dd>minute (0-59)</dd> 
<dt>11-15</dt> 
<dd>hour (0-23)</dd>
</dl> <p>The values of the date bytes are defined as follows:</p> <dl> 
<dt>0-4</dt> 
<dd>day of the month (1-31)</dd> 
<dt>5-8</dt> 
<dd>month (January = 1, February = 2, ...)</dd> 
<dt>9-15</dt> 
<dd>year offset from 1980 (1980 = 0, 1981 = 1, ...)</dd>
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_set_dostime</code>() and <code>zip_file_set_mtime</code>() fail if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_OPNOTSUPP</code>]</dt> 
<dd>Traditional PKWare encryption uses the file's mtime, therefore it cannot be changed without re-encrypting the data.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>The <var>archive</var> was opened in read-only mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_stat(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_set_mtime</code>() was added in libzip 1.0. <code>zip_file_set_dostime</code>() was added in libzip 1.6.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p> <h2>CAVEATS</h2>
<p>Following historical practice, the <code>zip_file_set_mtime</code>() function translates the time from the zip archive into the local time zone. If you want to avoid this, use the <code>zip_file_set_dostime</code>() function instead.</p>
