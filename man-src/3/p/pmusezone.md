---
title: "pmusezone(3)"
name: "pmusezone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmusezone/"
description: "pmUseZone – re-establish a reporting timezone"
---

<p><b>pmUseZone</b> - re-establish a reporting timezone</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmUseZone(const int <i>tz_handle</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The current reporting timezone effects the timezone used by <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3) and <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3).</p>
<p>The argument <i>tz_handle</i> identifies a reporting timezone as previously established by a call to <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3) or <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), and this becomes the current reporting timezone.</p> <h2>DIAGNOSTICS</h2>
<p>A return value less than zero indicates the value of <i>tz_handle</i> is not legal.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3) and <b><a href="/docs/linux/man/3-pmwhichzone/">pmWhichZone</a></b>(3).</p>
