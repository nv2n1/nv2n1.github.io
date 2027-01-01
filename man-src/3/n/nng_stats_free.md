---
title: "nng_stats_free(3)"
name: "nng_stats_free"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stats_free/"
description: "nng_stats_free – free statistics snapshot"
---

<p>nng_stats_free – free statistics snapshot</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef nng_stat nng_stat;
void nng_stats_free(nng_stat *);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stats_free() function deallocates a statistics snapshot previously collected with nng_stats_get(). After calling this, all values associated with the snapshot are invalidated.</p>

<p><br/>
<b>Important</b></p><p>Only the top of the collected statistics tree can be <br/> freed using this function.</p>
 <h2>RETURN VALUES</h2>
<p>None.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>nng_stats_get(3), nng_stat(5), nng(7)</p>
