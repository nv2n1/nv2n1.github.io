---
title: "nng_stat_type(3)"
name: "nng_stat_type"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_type/"
description: "nng_stat_type – get statistic type"
---

<p>nng_stat_type – get statistic type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
enum {
        NNG_STAT_SCOPE,
        NNG_STAT_LEVEL,
        NNG_STAT_COUNTER,
        NNG_STAT_STRING,
        NNG_STAT_BOOLEAN,
        NNG_STAT_ID
};
int nng_stat_type(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_type() function returns the type of the statistic <i>stat</i>.</p>
<p>The returned type will be one of the following values:</p>
<p>NNG_STAT_SCOPE</p>
<p>This is a placeholder providing scope, and carries no value on its own. Instead it is a parent node with child statistics (see nng_stat_child().)</p>
<p>NNG_STAT_LEVEL</p>
<p>This is a numeric statistic, but its value is a level, so rate calculations based on changes in this value should not be considered significant.</p>
<p>NNG_STAT_COUNTER</p>
<p>This is a numeric statistic that represents an increasing count, typically of events, messages, or bytes. Frequently, it is interesting to consider changes in this statistic divided by time to obtain a rate. (For example, throughput might be calculated as changes in a byte counter divided by the interval over which the change occurred.)</p>
<p>NNG_STAT_STRING</p>
<p>This is a string, and carries no numeric value. Instead the nng_stat_string() function should be used to obtain the value.</p>
<p>NNG_STAT_BOOLEAN</p>
<p>This is a boolean value. The nng_stat_value() function will return zero to represent a false value, and one to represent a true value.</p>
<p>NNG_STAT_ID: The statistic is a numeric ID. These are generally immutable values that represent an identity that might be used with another interface.</p>

<p><br/>
<b>Tip</b></p><p>For NNG_STAT_COUNTER and NNG_STAT_LEVEL statistics, the <br/> nng_stat_unit() function will provide more detail about the units measured by the static.</p>
 <h2>RETURN VALUES</h2>
<p>The statistic type for <i>stat</i>.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stat_string(3), nng_stat_unit(3), nng_stat_value(3), nng_stat(5), nng(7)</p>
