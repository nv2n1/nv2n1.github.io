---
title: "nng_stat_next(3)"
name: "nng_stat_next"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_next/"
description: "nng_stat_next – get next statistic"
---

<p>nng_stat_next – get next statistic</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
nng_stat *nng_stat_next(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_next() function returns the next sibling statistic of the statistic <i>stat</i>. If no more siblings are present, then NULL is returned.</p> <h2>RETURN VALUES</h2>
<p>The next sibling statistic of <i>stat</i>, or NULL if <i>stat</i> is the last sibling.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stat_child(3), nng_stats_get(3), nng_stat(5), nng(7)</p>
