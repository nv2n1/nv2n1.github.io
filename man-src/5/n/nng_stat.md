---
title: "nng_stat(5)"
name: "nng_stat"
section: "5"
letter: "n"
url: "/docs/linux/man/5-nng_stat/"
description: "nng_stat – statistic"
---

<p>nng_stat – statistic</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;</code></pre><h2>DESCRIPTION</h2>
<p>An nng_stat represents a statistic. All statistics have names (nng_stat_name()) and descriptions (nng_stat_desc()), and are typed (nng_stat_type()).</p>
<p>Most statistics are numeric, and thus carry a value (nng_stat_value()) and frequently also a unit that the value measures (nng_stat_unit()).</p>
<p>Some statistics however, are simply strings (nng_stat_string()), and thus carry no numeric value.</p>
<p>Statistics are organized as a tree, and any given statistic can have siblings (nng_stat_next()). Note however that generally only NNG_STAT_SCOPE statistics, which are act as placeholders in the tree (and carry no value), will have children (nng_stat_child()).</p>
<p>A tree of statistics is collected using nng_stats_get(), and can be freed when no longer needed with nng_stats_free(). This collection process is generally performed in a way to minimize impact to running operations, but there is still some impact caused by collection of statistics.</p>
<p>The time when a statistic’s value is captured can be obtained using nng_stat_timestamp(), which is useful for measuring rates of change in certain statistics.</p>

<p><br/>
<b>Note</b></p><p>The presence, names, and meanings of any given statistic are <br/> subject to change at any time. These statistics are provided as an aid for debugging, and should generally not be relied upon for programmatic behaviors.</p>
 
<p><br/>
<b>Note</b></p><p>Statistics may be disabled by build-time configuration options, <br/> in order to reduce program size and run-time overheads.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-libnng/">libnng</a>(3), <a href="/docs/linux/man/3-nng_stats_free/">nng_stats_free</a>(3), <a href="/docs/linux/man/3-nng_stats_get/">nng_stats_get</a>(3), <a href="/docs/linux/man/3-nng_stat_child/">nng_stat_child</a>(3), <a href="/docs/linux/man/3-nng_stat_desc/">nng_stat_desc</a>(3), <a href="/docs/linux/man/3-nng_stat_find/">nng_stat_find</a>(3), <a href="/docs/linux/man/3-nng_stat_find_dialer/">nng_stat_find_dialer</a>(3), <a href="/docs/linux/man/3-nng_stat_find_listener/">nng_stat_find_listener</a>(3), <a href="/docs/linux/man/3-nng_stat_find_socket/">nng_stat_find_socket</a>(3), <a href="/docs/linux/man/3-nng_stat_name/">nng_stat_name</a>(3), <a href="/docs/linux/man/3-nng_stat_next/">nng_stat_next</a>(3), <a href="/docs/linux/man/3-nng_stat_string/">nng_stat_string</a>(3), <a href="/docs/linux/man/3-nng_stat_timestamp/">nng_stat_timestamp</a>(3), <a href="/docs/linux/man/3-nng_stat_type/">nng_stat_type</a>(3), <a href="/docs/linux/man/3-nng_stat_unit/">nng_stat_unit</a>(3), <a href="/docs/linux/man/3-nng_stat_value/">nng_stat_value</a>(3), nng(7)</p>
