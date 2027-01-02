---
title: "tlsrpt_set_blocking(3)"
name: "tlsrpt_set_blocking"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tlsrpt_set_blocking/"
description: "tlsrpt_set_blocking – changes the `sendto` call within `tlsrpt_finish_delivery_request` to be blocking"
---

<p>tlsrpt_set_blocking – changes the `sendto` call within `tlsrpt_finish_delivery_request` to be blocking</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;tlsrpt.h&gt;
void tlsrpt_set_blocking()</code></pre><h2>DESCRIPTION</h2>
<p>The tlsrpt_set_blocking function changes the sendto call within tlsrpt_finish_delivery_request to be blocking. The default is non-blocking.</p> <h2>RETURN VALUE</h2>
<p>The tlsrpt_set_blocking function has no return value.</p> <h2>SEE ALSO</h2>
<p>man:tlsrpt_set_nonblocking[3]</p> <h2>AUTHOR</h2>
<p>Boris Lohner</p>
