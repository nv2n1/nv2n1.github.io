---
title: "zip_file_set_external_attributes(3)"
name: "zip_file_set_external_attributes"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_file_set_external_attributes/"
description: "zip_file_set_external_attributes – set external attributes for file in zip"
---

<p><code>zip_file_set_external_attributes</code> – set external attributes for file in zip</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_file_set_external_attributes(zip_t *archive, zip_uint64_t index, zip_flags_t flags, zip_uint8_t opsys, zip_uint32_t attributes);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_file_set_external_attributes</code>() function sets the operating system and external attributes for the file at position <var>index</var> in the zip archive. Currently, no <var>flags</var> are supported.</p>
<p>For a list of known <var>opsys</var> values, see zip_file_get_external_attributes(3).</p> <h2>RETURN VALUES</h2>
<p>Upon successful completion 0 is returned. Otherwise, -1 is returned and the error information in <var>archive</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p><code>zip_file_set_external_attributes</code>() fails if:</p>
<dl> 
<dt>[<code>ZIP_ER_INVAL</code>]</dt> 
<dd><var>index</var> is not a valid file index in <var>archive</var>.</dd> 
<dt>[<code>ZIP_ER_MEMORY</code>]</dt> 
<dd>Required memory could not be allocated.</dd> 
<dt>[<code>ZIP_ER_RDONLY</code>]</dt> 
<dd>The <var>archive</var> was opened in read-only mode.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_file_get_external_attributes(3)</p> <h2>HISTORY</h2>
<p><code>zip_file_set_external_attributes</code>() was added in libzip 0.11.2.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
