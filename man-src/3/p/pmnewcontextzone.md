---
title: "pmnewcontextzone(3)"
name: "pmnewcontextzone"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnewcontextzone/"
description: "pmNewContextZone – establish a reporting timezone based on a PMAPI context"
---

<p><b>pmNewContextZone</b> - establish a reporting timezone based on a PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNewContextZone(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The current reporting timezone affects the timezone used by <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3) and <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3).</p>
<p>If the current PMAPI context is an archive, <b>pmNewContextZone</b> uses the timezone from the archive label record to set the current reporting timezone.</p>
<p>If the current PMAPI context corresponds to a host source of metrics, <b>pmNewContextZone</b> executes a <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) to retrieve the value for the metric <i>pmcd.timezone</i> and uses that to set the current reporting timezone.</p>
<p>In both cases, <b>pmNewContextZone</b> returns a value to identify the current reporting timezone that may be used in a subsequent call to <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3) to restore this reporting timezone.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOCONTEXT</b></dt> 
<dd>the current PMAPI context is not valid</dd> 
<dt>other</dt> 
<dd>a return value less than zero indicates a fatal error from a system call, most likely <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmctime/">pmCtime</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmlocaltime/">pmLocaltime</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmnewzone/">pmNewZone</a></b>(3), <b><a href="/docs/linux/man/3-pmusezone/">pmUseZone</a></b>(3), <b><a href="/docs/linux/man/3-pmwhichzone/">pmWhichZone</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/7-environ/">environ</a></b>(7).</p>
