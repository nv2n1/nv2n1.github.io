---
title: "zip_error_system_type(3)"
name: "zip_error_system_type"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_system_type/"
description: "zip_error_system_type – return type of system error"
---

<p><code>zip_error_system_type</code> – return type of system error</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_error_system_type(const zip_error_t *ze);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>zip_error_system_type</code>() function returns the type of the system specific part for the zip_error <var>ze</var>. Currently, the following system types are defined:</p>
<dl> 
<dt><code>ZIP_ET_NONE</code></dt> 
<dd>System specific part of <var>ze</var> is unused.</dd> 
<dt><code>ZIP_ET_SYS</code></dt> 
<dd>System specific part of <var>ze</var> is an errno(2).</dd> 
<dt><code>ZIP_ET_ZLIB</code></dt> 
<dd>System specific part of <var>ze</var> is a <a href="/docs/linux/man/3-zlib/">zlib</a>(3) error.</dd>
</dl> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_code_system(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_system_type</code>() was added in libzip 1.0.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
