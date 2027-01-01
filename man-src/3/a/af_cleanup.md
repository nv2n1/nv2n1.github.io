---
title: "af_cleanup(3)"
name: "af_cleanup"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_cleanup/"
description: "af_errno, af_perror, af_errmsg, af_cleanup – AtFS error handling"
---

<p>af_errno, af_perror, af_errmsg, af_cleanup – AtFS error handling</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;</code></pre><p>int af_errno</p><pre><code>void af_perror (char *string)
char* af_errmsg (char *string)
int af_cleanup (void)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_errno</i> is the global AtFS error number variable. If an AtFS functions returns with an error, <i>af_errno</i> is set to indicate the appropriate error number. It is not cleared upon successful calls. The af_intro(3) manual page gives an overview of all error codes.</p>
<p><i>af_perror</i> produces a short error message of the form described in <a href="/docs/linux/man/3-perror/">perror</a>(3). This message will be written to standard error. If the last error encountered during an AtFS application was an AtFS-specific error, a corresponding message is generated, otherwise af_perror calls <a href="/docs/linux/man/3-perror/">perror</a>(3).</p>
<p><i>af_errmsg</i> does the same as af_perror but returns the message rather than writing to standard error. The result string resides in static memory and hence will be overwritten on subsequent calls of af_errmsg.</p>
<p><i>Af_cleanup</i> serves as cleanup routine upon premature termination of an AtFS application. It removes temporary files and frees all allocated memory.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-intro/">intro</a>(2), af_intro(3), <a href="/docs/linux/man/3-perror/">perror</a>(3)</p>
