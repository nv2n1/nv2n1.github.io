---
title: "nerr_handle(3)"
name: "nerr_handle"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nerr_handle/"
description: "nerr_handle – walk the NEOERR chain for a matching error (clearsilver)"
---

<p>nerr_handle – walk the NEOERR chain for a matching error (clearsilver)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/neo_err.h&gt;
int nerr_handle (NEOERR **err, NERR_TYPE type);</code></pre><h2>ARGUMENTS</h2>
<p>err - pointer to a pointer NEOERR <br/> type - the NEOERR type, as registered with nerr_register</p>
 <h2>DESCRIPTION</h2>
<p>nerr_handle is a convenience function. It is the equivalent of nerr_match, but it will also deallocate the error chain on a match.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nerr_error_traceback/">nerr_error_traceback</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass/">nerr_pass</a></b>(3), <b><a href="/docs/linux/man/3-nerr_error_string/">nerr_error_string</a></b>(3), <b><a href="/docs/linux/man/3-defined/">defined</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass_ctx/">nerr_pass_ctx</a></b>(3), <b>nerr_passf</b>(3), <b><a href="/docs/linux/man/3-nerr_init/">nerr_init</a></b>(3), <b><a href="/docs/linux/man/3-nerr_match/">nerr_match</a></b>(3), <b><a href="/docs/linux/man/3-nerr_log_error/">nerr_log_error</a></b>(3), <b><a href="/docs/linux/man/3-nerr_ignore/">nerr_ignore</a></b>(3), <b><a href="/docs/linux/man/3-nerr_register/">nerr_register</a></b>(3), <b>nerr_handle</b></p>
