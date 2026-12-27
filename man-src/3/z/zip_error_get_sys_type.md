---
title: "zip_error_get_sys_type(3)"
name: "zip_error_get_sys_type"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_get_sys_type/"
description: "zip_error_get_sys_type – get type of system error code (obsolete interface)"
---

<p><code>zip_error_get_sys_type</code> – get type of system error code (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_error_get_sys_type(int ze);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_error_get_sys_type</code>() is deprecated; use zip_error_init_with_code(3) and zip_error_system_type(3) instead.</p>
<p>Replace</p> <pre>int i = zip_error_get_sys_type(ze);</pre><p>with</p><pre>zip_error_t error;
zip_error_init_with_code(&amp;error, ze);
int i = zip_error_system_type(&amp;error);</pre> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_init_with_code(3), zip_error_system_type(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_get_sys_type</code>() was added in libzip 0.6. It was deprecated in libzip 1.0, use <code>zip_error_system_type</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
