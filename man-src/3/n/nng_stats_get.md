---
title: "nng_stats_get(3)"
name: "nng_stats_get"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stats_get/"
description: "nng_stats_get – get statistics snapshot"
---

<p>nng_stats_get – get statistics snapshot</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
int nng_stats_get(nng_stat **statsp)</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_get() function attempts to obtain a snapshot of all the various diagnostic statistics that are present in the system.</p>

<p><br/>
<b>Note</b></p><p>The process of collecting statistics is designed to have minimal <br/> impact on the system, but there is still some impact.</p>
 <p>The statistics are organized as a tree, rooted with a parent statistic of type NNG_STAT_SCOPE that carries no value, and which has an empty name. This parent statistic is returned through the <i>statsp</i> pointer.</p>
<p>The nng_stat_child() and nng_stat_next() function can be used to iterate over the the tree.</p>
<p>When no longer needed, the statistics can be freed with the nng_stats_free() function, but that function must be called only with the root statistic that is returned through the <i>statsp</i> pointer.</p>

<p><br/>
<b>Note</b></p><p>The values of individual statistics are guaranteed to be atomic, <br/> but due the way statistics are collected there can be discrepancies between them at certain times. For example, statistics counting bytes and messages received may not reflect the same number of messages, depending on when the snapshot is taken. This potential inconsistency arises as a result of optimizations to minimize the impact of statistics on actual operations.</p>
 
<p><br/>
<b>Note</b></p><p>The names, values, and semantics of statistics provided may change <br/> from release to release. These are provided for informational and debugging use only, and applications should not rely on the presence, names, or meanings of any individual statistics.</p>
 <h2>RETURN VALUES</h2>
<p>This function returns a pointer to the allocated memory on success, and NULL otherwise.</p> <h2>ERRORS</h2>
<p>NNG_ENOMEM</p>
<p>Insufficient free memory to collect statistics.</p>
<p>NNG_ENOTSUP</p>
<p>Statistics are not supported (compile time option).</p> <h2>SEE ALSO</h2>
<p>nng_stats_free(3), nng_stat_child(3), nng_stat_desc(3), nng_stat_name(3), nng_stat_next(3), nng_stat_string(3), nng_stat_type(3), nng_stat_timestamp(3), nng_stat_unit(3), nng_stat_value(3), nng_stat(5), nng(7)</p>
