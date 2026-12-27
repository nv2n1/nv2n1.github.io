---
title: "zip_source_stat(3)"
name: "zip_source_stat"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_source_stat/"
description: "zip_source_stat – get information about zip_source"
---

<p><code>zip_source_stat</code> – get information about zip_source</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_source_stat(zip_source_t *source, zip_stat_t *sb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_source_stat</code>() function obtains information about the zip source <var>source</var></p>
<p>The <var>sb</var> argument is a pointer to a <var>struct zip_source_stat</var> (shown below), into which information about the zip source is placed.</p> <pre>struct zip_source_stat {
    zip_uint64_t valid;                 /* which fields have valid values */
    const char *name;                   /* name of the file */
    zip_uint64_t index;                 /* index within archive */
    zip_uint64_t size;                  /* size of file (uncompressed) */
    zip_uint64_t comp_size;             /* size of file (compressed) */
    time_t mtime;                       /* modification time */
    zip_uint32_t crc;                   /* crc of file data */
    zip_uint16_t comp_method;           /* compression method used */
    zip_uint16_t encryption_method;     /* encryption method used */
    zip_uint32_t flags;                 /* reserved for future use */
};</pre><p>The structure pointed to by <var>sb</var> must be initialized with <code>zip_stat_init</code>(<var>3</var>) before calling <code>zip_source_stat</code>().</p><p>The <var>valid</var> field of the structure specifies which other fields are valid. Check if the flag defined by the following defines are in <var>valid</var> before accessing the fields:</p> <dl> 
<dt><code>ZIP_STAT_NAME</code></dt> 
<dd><var>name</var></dd> 
<dt><code>ZIP_STAT_INDEX</code></dt> 
<dd><var>index</var></dd> 
<dt><code>ZIP_STAT_SIZE</code></dt> 
<dd><var>size</var></dd> 
<dt><code>ZIP_STAT_COMP_SIZE</code></dt> 
<dd><var>comp_size</var></dd> 
<dt><code>ZIP_STAT_MTIME</code></dt> 
<dd><var>mtime</var></dd> 
<dt><code>ZIP_STAT_CRC</code></dt> 
<dd><var>crc</var></dd> 
<dt><code>ZIP_STAT_COMP_METHOD</code></dt> 
<dd><var>comp_method</var></dd> 
<dt><code>ZIP_STAT_ENCRYPTION_METHOD</code></dt> 
<dd><var>encryption_method</var></dd> 
<dt><code>ZIP_STAT_FLAGS</code></dt> 
<dd><var>flags</var></dd>
</dl> <p><i>NOTE</i>: Some fields may only be filled out after all data has been read from the source, for example the <var>crc</var> or <var>size</var> fields.</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>source</var> is set to indicate the error.</p> <h2>SEE ALSO</h2>
<p>libzip(3), <a href="/docs/linux/man/5-zip_source/">zip_source</a>(5)</p> <h2>HISTORY</h2>
<p><code>zip_source_stat</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
