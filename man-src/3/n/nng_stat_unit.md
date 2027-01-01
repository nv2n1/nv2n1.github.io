---
title: "nng_stat_unit(3)"
name: "nng_stat_unit"
section: "3"
letter: "n"
url: "/docs/linux/man/3-nng_stat_unit/"
description: "nng_stat_unit – get statistic unit"
---

<p>nng_stat_unit – get statistic unit</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;nng/nng.h&gt;
typedef struct nng_stat nng_stat;
enum {
        NNG_UNIT_NONE,
        NNG_UNIT_BYTES,
        NNG_UNIT_MESSAGES,
        NNG_UNIT_MILLIS,
        NNG_UNIT_EVENTS
};
int nng_stat_unit(nng_stat *stat);</code></pre><h2>DESCRIPTION</h2>
<p>The nng_stat_unit() function returns the unit of quantity measured by the statistic <i>stat</i>.</p>
<p>The returned value will be one of the following values:</p>
<p>NNG_UNIT_NONE</p>
<p>There are no particular units measured. In some cases there may be units, but the type of the unit will be obvious from the name (see nng_stat_name()) of the statistic.</p>
<p>NNG_UNIT_BYTES</p>
<p>The statistic is a count of bytes.</p>
<p>NNG_UNIT_MESSAGES</p>
<p>The statistic is a count of messages. Typically, one message corresponds to a single nng_msg structure.</p>
<p>NNG_UNIT_MILLIS</p>
<p>The statistic is a count of milliseconds.</p>
<p>NNG_STAT_EVENTS</p>
<p>The statistic is a count of some other type of event.</p>
<p>For statistics that are neither NNG_STAT_COUNTER nor NNG_STAT_LEVEL type (see nng_stat_type()), the unit will generally be NNG_UNIT_NONE.</p>

<p><br/>
<b>Tip</b></p><p>Normally rates can be calculated for NNG_STAT_COUNTER values for <br/> any of these units, but for NNG_UNIT_MILLIS rate calculations are generally meaningless.</p>
 <h2>RETURN VALUES</h2>
<p>The units measured by <i>stat</i>.</p> <h2>ERRORS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p>libnng(3), nng_stats_get(3), nng_stat_name(3), nng_stat_type(3), nng_stat_value(3), nng_msg(5), nng_stat(5), nng(7)</p>
