---
title: "pmlocaltime(3)"
name: "pmlocaltime"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmlocaltime/"
description: "pmLocaltime – convert the date and time for a reporting timezone"
---

<p><b>pmLocaltime</b> - convert the date and time for a reporting timezone</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;time.h&gt;</b> <br/> #include &lt;pcp/pmapi.h&gt;</p>
<p>struct tm *pmLocaltime(const time_t *<i>clock</i>, struct tm *<i>result</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmLocaltime</b> is very similar to <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3), except the timezone used is the current ``reporting timezone'' (rather than the default <b>TZ</b> environment variable scheme), and the result is returned into a caller-declared buffer (rather than a private buffer).</p>
<p>Like <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3) the time to be converted is passed via <i>clock</i>, and the <i>result</i> contains the components broken out in the elements of the <i>tm</i> struct.</p>
<p><b>pmLocaltime</b> returns <i>result</i> as the value of the function.</p>
<p>The default current reporting timezone is as defined by the <b>TZ</b> environment variable, so <b>pmLocaltime</b> and <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3) will initially produce a similar encoding of the date and time.</p>
<p>Use <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3) or <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) to establish a new current reporting timezone that will affect <b>pmLocaltime</b> but not <b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-localtime/">localtime</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
