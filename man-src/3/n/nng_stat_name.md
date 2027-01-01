---
title: "nng_stat_name(3)"
name: "nng_stat_name"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_name/"
description: "nng_stat_name – get statistic name"
---

<p>nng_stat_name – get statistic name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
const char *nng_stat_name(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_name() function returns the name for the statistic <i>stat</i>.</p>

<p><br/>
<b>Note</b></p><p>The global root statistic will have the empty string (&quot;&quot;) as it’s name.</p>
 <h2>RETURN VALUES</h2>
<p>The name of statistic <i>stat</i>.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stat(5), nng(7)</p>
