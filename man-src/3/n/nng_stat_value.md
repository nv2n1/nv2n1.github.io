---
title: "nng_stat_value(3)"
name: "nng_stat_value"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_value/"
description: "nng_stat_value – get statistic numeric value"
---

<p>nng_stat_value – get statistic numeric value</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
uint64_t nng_stat_value(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_value() function returns a numeric value for the statistic <i>stat</i>. If the statistic is not of numeric type, then zero is returned. See nng_stat_type() for a description of statistic types.</p> <h2>RETURN VALUES</h2>
<p>The numeric value associated with <i>stat</i>.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stat_bool(3), nng_stat_type(3), nng_stat_unit(3), nng_stat(5), nng(7)</p>
