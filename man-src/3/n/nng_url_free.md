---
title: "nng_url_free(3)"
name: "nng_url_free"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_url_free/"
description: "nng_url_free – free a URL structure"
---

<p>nng_url_free – free a URL structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
void nng_url_free(nng_url *url);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_url_free() function deallocates the <i>url</i> entirely, including any of its members.</p> <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_url_clone(3), nng_url_parse(3), nng_url(5), nng(7)</p>
