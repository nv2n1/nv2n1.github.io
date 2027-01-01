---
title: "nng_listener_id(3)"
name: "nng_listener_id"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_listener_id/"
description: "nng_listener_id – return numeric listener identifier"
---

<p>nng_listener_id – return numeric listener identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_listener_id(nng_listener l);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_listener_id() function returns a positive identifier for the listener <i>l</i>, if it is valid. Otherwise it returns -1.</p>

<p><br/>
<b>Note</b></p><p>A listener is considered valid if it was ever created with the <br/> nng_listener_create() or nng_listen() functions. listeners that are allocated on the stack or statically should be initialized with the macro NNG_LISTENER_INITIALIZER to ensure that they cannot be confused with a valid listener before they are created properly.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the positive value for the listener identifier, or -1 if the listener is invalid.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_listener(5), nng(7)</p>
