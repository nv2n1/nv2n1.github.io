---
title: "nng_dialer_close(3)"
name: "nng_dialer_close"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_dialer_close/"
description: "nng_dialer_close – close dialer"
---

<p>nng_dialer_close – close dialer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_dialer_close(nng_dialer d);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_dialer_close() function closes the dialer <i>d</i>. This also closes any nng_pipe objects that have been created by the dialer.</p>
<p>Once this function returns, the dialer <i>d</i> and any of its resources are deallocated. Therefore it is an error to attempt to access <i>d</i> after this function has returned. (Attempts to do so will result in NNG_ECLOSED errors.)</p>
<p>Dialers are implicitly closed when the socket they are associated with is closed.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ECLOSED</p>
<p>Parameter <i>d</i> does not refer to an open dialer.</p> <h2>SEE ALSO</h2>
<p>nng_close(3), nng_dial(3), nng_dialer_create(3) nng_strerror(3), nng_dialer(5), nng(7)</p>
