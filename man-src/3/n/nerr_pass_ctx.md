---
title: "nerr_pass_ctx(3)"
name: "nerr_pass_ctx"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nerr_pass_ctx/"
description: "nerr_pass_ctx – pass a clearsilver error up a level in the call chain"
---

<p>nerr_pass_ctx – pass a clearsilver error up a level in the call chain</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;util/neo_err.h&gt;
nerr_pass_ctx()</code></pre><h2>ARGUMENTS</h2>
<p>with the macro, the function name, file and lineno are <br/> automagically recorded. Just pass the error and <br/> a printf format string giving more information about where <br/> the error is occuring.</p>
 <h2>DESCRIPTION</h2>
<p>this function is used to pass an error up a level in the call chain (ie, if the error isn't handled at the current level). This allows us to track the traceback of the error. This version includes context information about lower errors</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-nerr_error_traceback/">nerr_error_traceback</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass/">nerr_pass</a></b>(3), <b><a href="/docs/linux/man/3-nerr_error_string/">nerr_error_string</a></b>(3), <b><a href="/docs/linux/man/3-defined/">defined</a></b>(3), <b><a href="/docs/linux/man/3-nerr_pass_ctx/">nerr_pass_ctx</a></b>(3), <b>nerr_passf</b>(3), <b><a href="/docs/linux/man/3-nerr_init/">nerr_init</a></b>(3), <b><a href="/docs/linux/man/3-nerr_match/">nerr_match</a></b>(3), <b><a href="/docs/linux/man/3-nerr_log_error/">nerr_log_error</a></b>(3), <b><a href="/docs/linux/man/3-nerr_ignore/">nerr_ignore</a></b>(3), <b><a href="/docs/linux/man/3-nerr_register/">nerr_register</a></b>(3), <b>nerr_handle</b></p>
