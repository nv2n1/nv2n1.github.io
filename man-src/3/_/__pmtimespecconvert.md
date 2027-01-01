---
title: "__pmtimespecConvert(3)"
name: "__pmtimespecconvert"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmtimespecconvert/"
description: "__pmtimevalConvert, __pmtimespecConvert – convert tm structure into seconds"
---

<p><b>__pmtimevalConvert</b>, <b>__pmtimespecConvert</b> - convert <b>tm</b> structure into seconds</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmtimevalConvert(struct tm *<i>tmin</i>, <br/> struct timeval *<i>origin</i>, struct timeval *<i>rslt</i>); <br/> <br/> int __pmtimespecConvert(struct tm *<i>tmin</i>, <br/> struct timespec *<i>origin</i>, struct timespec *<i>rslt</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmtimevalConvert</b> and <b>__pmtimespecConvert</b> accept a <b>tm</b> structure that has been filled in by <b>__pmParseCtime</b>(3) and a reference time point <b>origin</b>, and fills in the given <b>rslt</b> structure with the time the user meant when specifying a partial <b>ctime</b> or positive or negative time <b>interval</b>.</p>
<p>Typically, the argument <b>origin</b> is the start time for a set of PCP archives, unless the user specified a negative <b>interval</b> offset, in which case it is the end time of the archive.</p>
<p><b>__pmtimevalConvert</b> and <b>__pmtimespecConvert</b> return 0 if successful. They return -1 and write an error message to <b>stderr</b>, if an error is detected.</p>
<p>Use <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3) or <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) to establish a new current timezone that will effect <b>__pmtimevalConvert</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>__pmParseCtime</b>(3), <b>__pmtimevalParse</b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3), <b><a href="/docs/linux/man/3-pmparsetimewindow/">pmParseTimeWindow</a></b>(3) and <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3).</p>
