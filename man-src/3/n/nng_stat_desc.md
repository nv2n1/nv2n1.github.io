---
title: "nng_stat_desc(3)"
name: "nng_stat_desc"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_desc/"
description: "nng_stat_desc – get statistic description"
---

<p>nng_stat_desc – get statistic description</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
const char *nng_stat_desc(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_desc() function returns a brief, human-readable description for the statistic <i>stat</i>.</p>

<p><br/>
<b>Tip</b></p><p>This description can be used for a tool-tip in user interfaces <br/> displaying these statistic values.</p>
 
<p><br/>
<b>Note</b></p><p>At this time, only English descriptions are provided.</p>
 <h2>RETURN VALUES</h2>
<p>The description of statistic <i>stat</i>.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_name(3), nng_stats_get(3), nng_stat(5), nng(7)</p>
