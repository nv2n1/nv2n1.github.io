---
title: "zip_error(5)"
name: "zip_error"
section: "5"
letter: "z"
url: "/docs/linux/man/5-zip_error/"
description: "zip_error – error information"
---

<p><code>zip_error</code> – error information</p> <h2>LIBRARY</h2>
<p>libzip (-lzip)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;zip.h&gt;
zip_error_t error;</code></pre><h2>DESCRIPTION</h2>
<p>A <code>zip_error</code> represents information about an error. It is usually allocated directly on the stack or as member of another structure, not via a pointer.</p>
<p>It is initialized with zip_error_init(3) or zip_error_init_with_code(3).</p>
<p>The type of error can be accessed with zip_error_code_zip(3) and zip_error_code_system(3). It can be converted to a human readable string with zip_error_strerror(3).</p>
<p>After use, it should be cleaned up with zip_error_fini(3).</p> <h2>SEE ALSO</h2>
<p>zip_error_code_system(3), zip_error_code_zip(3), zip_error_fini(3), zip_error_init(3), zip_error_init_with_code(3), zip_error_strerror(3)</p> <h2>AUTHORS</h2>
<p>Dieter Baron &lt;<a href="mailto:dillo@nih.at">dillo@nih.at</a>&gt; and Thomas Klausner &lt;<a href="mailto:wiz@gatalith.at">wiz@gatalith.at</a>&gt;</p>
