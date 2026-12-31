---
title: "nerr_register(3)"
name: "nerr_register"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nerr_register/"
description: "nerr_register – register a clearsilver error type"
---

<p>nerr_register – register a clearsilver error type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/neo_err.h&gt;
NEOERR *nerr_register (NERR_TYPE *err, const char *name);</code></pre><h2>ARGUMENTS</h2>
<p>err - pointer to a NERR_TYPE <br/> name - pretty name for the error type</p>
 <h2>DESCRIPTION</h2>
<p>register an error type. This will assign a numeric value to the type, and keep track of the &quot;pretty name&quot; for it.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nerr_error_traceback/">nerr_error_traceback</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass/">nerr_pass</a></b>(3), <b><a href="/docs/linux/man/3-nerr_error_string/">nerr_error_string</a></b>(3), <b><a href="/docs/linux/man/3-defined/">defined</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass_ctx/">nerr_pass_ctx</a></b>(3), <b>nerr_passf</b>(3), <b><a href="/docs/linux/man/3-nerr_init/">nerr_init</a></b>(3), <b><a href="/docs/linux/man/3-nerr_match/">nerr_match</a></b>(3), <b><a href="/docs/linux/man/3-nerr_log_error/">nerr_log_error</a></b>(3), <b><a href="/docs/linux/man/3-nerr_ignore/">nerr_ignore</a></b>(3), <b><a href="/docs/linux/man/3-nerr_register/">nerr_register</a></b>(3), <b>nerr_handle</b></p>
