---
title: "nng_ctx_id(3)"
name: "nng_ctx_id"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_ctx_id/"
description: "nng_ctx_id – return numeric context identifier"
---

<p>nng_ctx_id – return numeric context identifier</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
int nng_ctx_id(nng_ctx c);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_ctx_id() function returns a positive identifier for the context <i>c</i>, if it is valid. Otherwise it returns -1.</p>

<p><br/>
<b>Note</b></p><p>A context is considered valid if it was ever opened with <br/> nng_ctx_open() function. Contexts that are allocated on the stack or statically should be initialized with the macro NNG_CTX_INITIALIZER to ensure that they cannot be confused with a valid context before they are opened.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns the positive value for the context identifier, or -1 if the context is invalid.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_ctx(5), nng(7)</p>
