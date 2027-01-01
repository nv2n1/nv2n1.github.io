---
title: "nng_stat_find_listener(3)"
name: "nng_stat_find_listener"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_find_listener/"
description: "nng_stat_find_listener – find listener statistics"
---

<p>nng_stat_find_listener – find listener statistics</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
typedef struct nng_listener nng_listener;
nng_stat *nng_stat_find_listener(nng_stat *stat, nng_listener listener);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_find_listener() function returns the statistics tree within <i>stat</i> associated with the listener <i>listener</i>, if such a tree exists. Otherwise NULL is returned.</p>
<p>Generally, there will be child statistics of the returned value, each corresponding to a specific metric. These can be further scanned using either nng_stat_find(3) or by walking the tree with nng_stat_child(3).</p> <h2>RETURN VALUES</h2>
<p>The matching statistic, or NULL if no match is found.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stat_child(3), nng_stat_find(3), nng_stat_find_dialer(3), nng_stat_find_socket(3), nng_stats_get(3), nng_stat(5), nng(7)</p>
