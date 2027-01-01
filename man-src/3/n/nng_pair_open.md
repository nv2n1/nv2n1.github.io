---
title: "nng_pair_open(3)"
name: "nng_pair_open"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_pair_open/"
description: "nng_pair_open – create pair socket"
---

<p>nng_pair_open – create pair socket</p> <h2>SYNOPSIS</h2>
<p>Version 0</p><pre><code>#include &lt;nng/protocol/pair0/pair.h&gt;
int nng_pair0_open(nng_socket *s);
int nng_pair0_open_raw(nng_socket *s);</code></pre><p>Version 1</p><pre><code>#include &lt;nng/protocol/pair1/pair.h&gt;
int nng_pair1_open(nng_socket *s);
int nng_pair1_open_raw(nng_socket *s);
int nng_pair1_open_poly(nng_socktet *s);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_pair0_open() and nng_pair1_open() functions create a <i>pair</i> version 0 or version 1 socket and return it at the location pointed to by <i>s</i>.</p>
<p>The nng_pair0_open_raw() and nng_pair1_open_raw() functions create a <i>pair</i> version 0 or version 1 socket in raw mode and return it at the location pointed to by <i>s</i>.</p>
<p>The nng_pair1_open_poly() function opens a pair version 1 socket in polyamorous mode.</p>

<p><br/>
<b>Note</b></p><p>Polyamorous mode is deprecated and should not be used in new applications. <br/> The nng_pair1_open_poly() function will likely be removed in a future release.</p>
 <h2>RETURN VALUES</h2>
<p>These functions returns 0 on success, and non-zero otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient memory is available.</p>
<p>NNG_ENOTSUP</p>
<p>The protocol is not supported.</p> <h2>SEE ALSO</h2>
<p>nng_socket(5), nng_pair(7), nng(7)</p>
