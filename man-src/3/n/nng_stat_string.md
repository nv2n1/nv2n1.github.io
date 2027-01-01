---
title: "nng_stat_string(3)"
name: "nng_stat_string"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_string/"
description: "nng_stat_string – get statistic string value"
---

<p>nng_stat_string – get statistic string value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
const char *nng_stat_string(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_string() function returns a string value for the statistic <i>stat</i>, which must be of type NNG_STAT_STRING (see nng_stat_type(3)).</p>
<p>If the statistic is not of type NNG_STAT_STRING, then NULL will be returned.</p>

<p><br/>
<b>Note</b></p><p>The returned string is valid until nng_stats_free() is called to <br/> free the memory for the snapshot.</p>
 <h2>RETURN VALUES</h2>
<p>The string value associated with <i>stat</i>, or NULL if the statistic is not a string type.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stats_type(3), nng_stats_value(3), nng_stat(5), nng(7)</p>
