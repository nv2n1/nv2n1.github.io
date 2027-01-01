---
title: "__pmParseCtime(3)"
name: "__pmparsectime"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__pmparsectime/"
description: "__pmParseCtime – convert ctime(3) string to tm structure"
---

<p><b>__pmParseCtime</b> - convert <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) string to <b>tm</b> structure</p> <h2>C SYNOPSIS</h2>
<p><b>#include &quot;pmapi.h&quot;</b> <br/> #include &quot;libpcp.h&quot;</p>
<p>int __pmParseCtime(const char *<i>string</i>, <br/> struct tm *<i>rslt</i>, char **<i>errmsg</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>CAVEAT</h2>
<p>This documentation is intended for internal Performance Co-Pilot (PCP) developer use.</p>
<p>These interfaces are not part of the PCP APIs that are guaranteed to remain fixed across releases, and they may not work, or may provide different semantics at some point in the future.</p> <h2>DESCRIPTION</h2>
<p><b>__pmParseCtime</b> reverses the <b><a href="/docs/linux/man/3-asctime/">asctime</a></b>(3) function. It accepts a <b>string</b> specifying a time, and fills in the given <b>tm</b> structure.</p>
<p><i>string</i> is either a fully specified date and time in the format <i>Day MMM DD HH:MM:SS YYYY</i> (e.g &quot;Mon Mar 4 13:07:47 1996&quot;) or a partially specified date and time like &quot;1996&quot;, &quot;Mar 1996&quot;, &quot;Mar 4 1996&quot;, &quot;Mar&quot;, &quot;13:07:47&quot;, &quot;13:07&quot;, &quot;Mar 4 13:07:47&quot;,.... For a partially specified date and time, the order of the fields must be preserved and missing fields are filled in from the current date and time.</p>
<p>The seconds component (<i>SS</i>) may be a floating point number, for example the time &quot;13:07:47.5&quot;. The 12 hour clock is also supported, so &quot;13:07&quot; and &quot;1:07 pm&quot; are equivalent.</p>
<p><b>__pmParseCtime</b> returns 0 if successful. It returns -1 and a dynamically allocated error message string in <b>errmsg</b>, if the given <b>string</b> does not parse. Be sure to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the error message string.</p>
<p>The <b>tm</b> structure returned in <b>rslt</b> should only be used as an argument to either the <b>__pmtimevalConvert</b> function or the <b>__pmtimespecConvert</b> function, as it contains encoded information that will only be correctly interpreted by these routines.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>__pmtimespecConvert</b>(3), <b>__pmtimevalConvert</b>(3), <b>__pmtimespecParse</b>(3) <b>__pmtimevalParse</b>(3) and <b><a href="/docs/linux/man/3-pmparseinterval/">pmParseInterval</a></b>(3).</p>
