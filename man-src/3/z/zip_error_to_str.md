---
title: "zip_error_to_str(3)"
name: "zip_error_to_str"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zip_error_to_str/"
description: "zip_error_to_str – get string representation of zip error (obsolete interface)"
---

<p><code>zip_error_to_str</code> – get string representation of zip error (obsolete interface)</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
int
zip_error_to_str(char *buf, zip_uint64_t len, int ze, int se);</code></pre><h2>DESCRIPTION</h2>
<p>The function <code>zip_error_to_str</code>() is deprecated; use zip_error_init_with_code(3) and zip_error_strerror(3) instead.</p>
<p>Replace</p> <pre>char buf[BUFSIZE];
zip_error_to_str(buf, sizeof(buf), ze, se);
printf(&quot;%s&quot;, buf);</pre><p>with</p><pre>zip_error_t error;
zip_error_init_with_code(&amp;error, ze);
printf(&quot;%s&quot;, zip_error_strerror(&amp;error));
zip_error_fini(&amp;error);</pre> <h2>SEE ALSO</h2>
<p>libzip(3), zip_error_init_with_code(3), zip_error_strerror(3)</p> <h2>HISTORY</h2>
<p><code>zip_error_to_str</code>() was added in libzip 0.6. In libzip 0.10 the type of <var>len</var> was changed from <var>size_t</var> to <var>zip_uint64_t</var>. It was deprecated in libzip 1.0, use <code>zip_error_init_with_code</code>() and <code>zip_error_strerror</code>() instead.</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
