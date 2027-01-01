---
title: "nng_stat_bool(3)"
name: "nng_stat_bool"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_bool/"
description: "nng_stat_bool – get statistic Boolean value"
---

<p>nng_stat_bool – get statistic Boolean value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
bool nng_stat_bool(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_bool() function returns the Boolean value for the statistic <i>stat</i>. Otherwise, if the statistic is not of Boolean type, the result is indeterminate. See nng_stat_type() for a description of statistic types.</p> <h2>RETURN VALUES</h2>
<p>The boolean value associated with <i>stat</i>.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stat_type(3), nng_stat_unit(3), nng_stat_value(3), nng_stat(5), nng(7)</p>
