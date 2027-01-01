---
title: "__pmMktime(3)"
name: "__pmmktime"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmmktime/"
description: "__pmMktime – convert a tm structure to a calendar time"
---

<p><b>__pmMktime</b> - convert a <b>tm</b> structure to a calendar time</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;time.h&gt;</b> <br/> #include &quot;pmapi.h&quot; <br/> #include &quot;libpcp.h&quot;</p>
<p>time_t __pmMktime(struct tm *<i>timeptr</i>);</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmMktime</b> is very similar to <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3), except the timezone used is the current ``reporting timezone'' (rather than the default <b>TZ</b> environment variable scheme).</p>
<p>Like <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3) the time to be converted is passed via <i>timeptr</i>, and the function result contains the calendar time (the number of seconds since 00:00:00 UTC, January 1, 1970).</p>
<p>The default current reporting timezone is as defined by the <b>TZ</b> environment variable, so <b>__pmMktime</b> and <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3) will initially produce similar conversions.</p>
<p>Use <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3) or <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) to establish a new current reporting timezone that will effect <b>__pmMktime</b> but not <b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-mktime/">mktime</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3) and <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3).</p>
