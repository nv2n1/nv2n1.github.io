---
title: "nng_duration(5)"
name: "nng_duration"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_duration/"
description: "nng_duration – relative time in milliseconds"
---

<p>nng_duration – relative time in milliseconds</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef int32_t nng_duration;
#define NNG_DURATION_INFINITE (-1)
#define NNG_DURATION_DEFAULT  (-2)
#define NNG_DURATION_ZERO     (0)</code></pre><h2>DESCRIPTION</h2>
<p>An nng_duration is a relative time, measured in milliseconds. This type is most often used in conjunction with timers and timeouts.</p>
<p>A couple of special values have been set aside, and carry special meanings.</p>
<p>NNG_DURATION_DEFAULT</p>
<p>Indicates a context-specific default value should be used.</p>
<p>NNG_DURATION_INFINITE</p>
<p>Effectively an infinite duration; used most often to disable timeouts.</p>
<p>NNG_DURATION_ZERO</p>
<p>Zero length duration; used to perform a single polling operation.</p> <h2>SEE ALSO</h2>
<p>nng_options(5), nng(7)</p>
