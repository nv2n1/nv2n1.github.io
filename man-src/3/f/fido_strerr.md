---
title: "fido_strerr(3)"
name: "fido_strerr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_strerr/"
description: "fido_strerr – FIDO2 error codes"
---

<p><code>fido_strerr</code> – FIDO2 error codes</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
const char *
fido_strerr(int n);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_strerr</code>() function translates the error code <var>n</var> into a readable string, where <var>n</var> is an error code defined in <code>&lt;fido/err.h&gt;</code>. <code>fido_strerr</code>() never returns NULL. Returned pointers point to static strings.</p>
