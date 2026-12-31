---
title: "pmnewzone(3)"
name: "pmnewzone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnewzone/"
description: "pmNewZone – establish a reporting timezone"
---

<p><b>pmNewZone</b> - establish a reporting timezone</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNewZone(const char *<i>tz</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The current reporting timezone affects the timezone used by <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3) and <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3).</p>
<p>The argument <i>tz</i> defines a timezone string, in the format described for the <b>TZ</b> environment variable, see <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
<p><b>pmNewZone</b> sets the current reporting timezone, and returns a value that may be used in a subsequent call to <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) to restore this reporting timezone.</p> <h2>DIAGNOSTICS</h2>
<p>A return value less than zero indicates a fatal error from a system call, most likely <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontextzone/">pmNewContextZone</a></b>(3), <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3), <b><a href="/docs/linux/man/3-pmwhichzone/">pmWhichZone</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
