---
title: "nng_url_clone(3)"
name: "nng_url_clone"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_url_clone/"
description: "nng_url_clone – clone URL structure"
---

<p>nng_url_clone – clone URL structure</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_url_clone(nng_url **dup, nng_url *orig);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_url_clone() makes a clone of the original URL structure <i>orig</i>, and saves the result in the location pointed by <i>dup</i>. This clone includes fully duplicating each of the member fields.</p>
<p>The new nng_url structure can be disposed of using nng_url_free() when it is no longer needed.</p> <h2>RETURN VALUES</h2>
<p>This function returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory exists to duplicate a message.</p> <h2>SEE ALSO</h2>
<p>nng_url_free(3), nng_url_parse(3), nng_strerror(3), nng_url(5), nng(7)</p>
