---
title: "pmctime(3)"
name: "pmctime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmctime/"
description: "pmCtime – format the date and time for a reporting timezone"
---

<p><b>pmCtime</b> - format the date and time for a reporting timezone</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;time.h&gt;</b> <br/> #include &lt;pcp/pmapi.h&gt;</p>
<p>char *pmCtime(const time_t *<i>clock</i>, char *<i>buf</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmCtime</b> is very similar to <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), except the timezone used is the current ``reporting timezone'' (rather than the default <b>TZ</b> environment variable scheme), and the result is returned into a caller-declared buffer (rather than a private buffer).</p>
<p>Like <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) the time to be converted is passed via <i>clock</i>, and the result in <i>buf</i> is fixed width fields in the format:</p>
<p> <br/> Fri Sep 13 00:00:00 1986\n\0</p>
<p>The result buffer <i>buf</i> must be at least 26 bytes long, and no attempt is made to check this. <b>pmCtime</b> returns <i>buf</i> as the value of the function.</p>
<p>The default current reporting timezone is as defined by the <b>TZ</b> environment variable, so <b>pmCtime</b> and <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3) will initially produce similar encoding of the date and time.</p>
<p>Use <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3) or <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) to establish a new current reporting timezone that will effect <b>pmCtime</b> but not <b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-ctime/">ctime</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3) and <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3).</p>
