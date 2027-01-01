---
title: "nng_stat_child(3)"
name: "nng_stat_child"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_child/"
description: "nng_stat_child – get child statistic"
---

<p>nng_stat_child – get child statistic</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
nng_stat *nng_stat_child(nng_stat *parent);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_child() function returns the first child statistic of the statistic <i>parent</i>. If no children are present, then NULL is returned.</p>

<p><br/>
<b>Tip</b></p><p>Only statistics with type (see nng_stat_type()) <br/> of NNG_STAT_SCOPE will have children.</p>
 <h2>RETURN VALUES</h2>
<p>The first child statistic of <i>parent</i>, or NULL if <i>parent</i> has no children.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stat_next(3), nng_stats_get(3), nng_stat(5), nng(7)</p>
