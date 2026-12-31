---
title: "nerr_error_string(3)"
name: "nerr_error_string"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nerr_error_string/"
description: "nerr_error_string – return the string associated with a clearsilver error"
---

<p>nerr_error_string – return the string associated with a clearsilver error</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/neo_err.h&gt;
void nerr_error_string (NEOERR *err, STRING *str);</code></pre><h2>ARGUMENTS</h2>
<p>err - error <br/> str - string to which the data is appended</p>
 <h2>DESCRIPTION</h2>
<p>returns the string associated with an error (the bottom level of the error chain)</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nerr_error_traceback/">nerr_error_traceback</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass/">nerr_pass</a></b>(3), <b><a href="/docs/linux/man/3-nerr_error_string/">nerr_error_string</a></b>(3), <b><a href="/docs/linux/man/3-defined/">defined</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass_ctx/">nerr_pass_ctx</a></b>(3), <b>nerr_passf</b>(3), <b><a href="/docs/linux/man/3-nerr_init/">nerr_init</a></b>(3), <b><a href="/docs/linux/man/3-nerr_match/">nerr_match</a></b>(3), <b><a href="/docs/linux/man/3-nerr_log_error/">nerr_log_error</a></b>(3), <b><a href="/docs/linux/man/3-nerr_ignore/">nerr_ignore</a></b>(3), <b><a href="/docs/linux/man/3-nerr_register/">nerr_register</a></b>(3), <b>nerr_handle</b></p>
