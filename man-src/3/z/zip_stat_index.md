---
title: "zip_stat_index(3)"
name: "zip_stat_index"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_stat_index/"
description: "zip_stat, zip_stat_index – get information about file"
---

<p><code>zip_stat</code>, <code>zip_stat_index</code> – get information about file</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_stat(zip_t *archive, const char *fname, zip_flags_t flags, zip_stat_t *sb);
int
zip_stat_index(zip_t *archive, zip_uint64_t index, zip_flags_t flags, zip_stat_t *sb);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_stat</code>() function obtains information about the file named <var>fname</var> in <var>archive</var>. The <var>flags</var> argument specifies how the name lookup should be done. Its values are described in zip_name_locate(3). Also, <code>ZIP_FL_UNCHANGED</code> may be <i>or</i>'ed to it to request information about the original file in the archive, ignoring any changes made.</p>
<p>The <code>zip_stat_index</code>() function obtains information about the file at position <var>index</var>.</p>
<p>The <var>sb</var> argument is a pointer to a <var>struct zip_stat</var> (shown below), into which information about the file is placed.</p> <pre>struct zip_stat {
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
};</pre><p>The structure pointed to by <var>sb</var> must be allocated before calling <code>zip_stat</code>() or <code>zip_stat_index</code>().</p><p>The <var>valid</var> field of the structure specifies which other fields are valid. Check if the flag defined by the following defines are in <var>valid</var> before accessing the fields:</p> <dl> 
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
</dl> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The function <code>zip_stat</code>() can fail for any of the errors specified for the routine zip_name_locate(3).</p>
<p>The function <code>zip_stat_index</code>() fails and sets the error information to <code>ZIP_ER_INVAL</code> if <var>index</var> is invalid. If <code>ZIP_FL_UNCHANGED</code> is not set and no information can be obtained from the source callback, the error information is set to <code>ZIP_ER_CHANGED</code>.</p> <h2>SEE ALSO</h2>
<p>libzip(3), zip_get_num_entries(3), zip_name_locate(3), zip_stat_init(3)</p> <h2>HISTORY</h2>
<p><code>zip_stat</code>() was added in libzip 0.6. In libzip 0.11 the type of <var>flags</var> was changed from <var>int</var> to <var>zip_flags_t</var>.</p>
<p><code>zip_stat_index</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>index</var> was changed from <var>int</var> to <var>zip_uint64_t</var>. In libzip 0.11 the type of <var>flags</var> was changed from <var>int</var> to <var>zip_flags_t</var>.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
