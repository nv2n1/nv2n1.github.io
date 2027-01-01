---
title: "nng_stat_find(3)"
name: "nng_stat_find"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_find/"
description: "nng_stat_find – find statistic by name"
---

<p>nng_stat_find – find statistic by name</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
nng_stat *nng_stat_find(nng_stat *stat, const char *name);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_find() function searches the statistics tree <i>stat</i>, looking for a statistic whose name is <i>name</i>. If it finds one, it returns it. Otherwise NULL is returned.</p>

<p><br/>
<b>Note</b></p><p>If multiple statistics have that name, then only the first match is returned.</p>
 <h2>RETURN VALUES</h2>
<p>The matching statistic, or NULL if no match is found.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stat_child(3), nng_stat_find_dialer(3), nng_stat_find_listner(3), nng_stat_find_socket(3), nng_stats_get(3), nng_stat(5), nng(7)</p>
