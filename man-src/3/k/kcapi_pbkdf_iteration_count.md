---
title: "kcapi_pbkdf_iteration_count(3)"
name: "kcapi_pbkdf_iteration_count"
section: "3"
letter: "k"
url: "/docs/linux/man/3-kcapi_pbkdf_iteration_count/"
description: "kcapi_pbkdf_iteration_count – Calculate numbers of iterations for a PBKDF"
---

<p>kcapi_pbkdf_iteration_count – Calculate numbers of iterations for a PBKDF</p> <h2>SYNOPSIS</h2>
<pre><code>uint32_t kcapi_pbkdf_iteration_count(const char * hashname, uint64_t timeshresh);</code></pre><h2>ARGUMENTS</h2>
<p><i>hashname</i></p>
<p>[in] kernel crypto API name of a keyed hash (e.g. hmac(sha1))</p>
<p><i>timeshresh</i></p>
<p>[in] Time duration in nanoseconds that the PBKDF operation shall at least require. If that value is 0, a default of (1&lt;&lt;27) nanoseconds is used.</p> <h2>DESCRIPTION</h2>
<p>The function measures the time the PBKDF operation takes for different round counts for the given keyed message digest type.</p>
<p>The result should be taken as the iteration count for a PBKDF operation.</p>
<p>If an error occurs with the PBKDF calculation, a value of 1&lt;&lt;18 is returned.</p>
<p><i>return</i> number of iterations a PBKDF should take on this computer.</p> <h2>AUTHOR</h2>
<p><b>Stephan Mueller</b> &lt;smueller@chronox.de&gt;</p>
<p>Author.</p>
