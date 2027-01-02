---
title: "libwget-error(3)"
name: "libwget-error"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libwget-error/"
description: "libwget-error – Error functions"
---

<p>libwget-error – Error functions</p> <h2>SYNOPSIS</h2>
<h3>Functions</h3><pre><code>const char * wget_strerror (wget_error err)</code></pre><h2>Detailed Description</h2>
<p>Here are th implementations of libwget error functions.</p> <h2>Function Documentation</h2> <h3>const char * wget_strerror (wget_error err)</h3>
<p><b>Parameters</b></p>
<p><i>rc</i> Error code from another libwget function</p>
<p><b>Returns</b></p>
<p>A humanly readable string describing error</p>
<p>Convert an internal libwget error code to a humanly readable string. The returned pointer must not be de-allocated by the caller.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for wget2 from the source code.</p>
