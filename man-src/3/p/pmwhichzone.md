---
title: "pmwhichzone(3)"
name: "pmwhichzone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmwhichzone/"
description: "pmWhichZone – return current reporting timezone"
---

<p><b>pmWhichZone</b> - return current reporting timezone</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmWhichZone(char **<i>tz</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The current reporting timezone effects the timezone used by <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3) and <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3).</p>
<p><b>pmWhichZone</b> returns the handle of the current timezone, as previously established by a call to <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3) or <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3). If the call is successful (i.e. there exists a current reporting timezone) then a non-negative integer is returned and <i>tz</i> is set to point to a static buffer containing the timezone string itself.</p> <h2>DIAGNOSTICS</h2>
<p>A return value less than zero indicates there is no current reporting timezone.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3) and <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3).</p>
