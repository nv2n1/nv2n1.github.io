---
title: "nng_stat_timestamp(3)"
name: "nng_stat_timestamp"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_timestamp/"
description: "nng_stat_timestamp – get statistic timestamp"
---

<p>nng_stat_timestamp – get statistic timestamp</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
uint64_t nng_stat_timestamp(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_timestamp() function returns the a timestamp, which is measured as a number of milliseconds since some arbitrary value in the past.</p>
<p>Even within the same snapshot, statistics might have different timestamp values, as the timestamp represents the time when that particular statistic was captured.</p>

<p><br/>
<b>Tip</b></p><p>These values are intended to facilitate calculation of rates, by <br/> comparing values from one snapshot with a subsequent one.</p>
 
<p><br/>
<b>Tip</b></p><p>The values used here have the same offset as the <br/> nng_clock() supplemental function. This can be useful when converting these values to local clock time.</p>
 <h2>RETURN VALUES</h2>
<p>The timestamp when <i>stat</i> was captured, measured as a number of milliseconds since some time in the past.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stat_value(3), nng_clock(3supp), nng_stat(5), nng(7)</p>
