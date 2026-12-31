---
title: "pmwhichcontext(3)"
name: "pmwhichcontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmwhichcontext/"
description: "pmWhichContext – identify the current PMAPI context"
---

<p><b>pmWhichContext</b> - identify the current PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmWhichContext(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on some host, or an archive of performance metrics as created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p><b>pmWhichContext</b> returns a handle for the current PMAPI context, that may be used in the associated PMAPI routines that require a handle to identify a PMAPI context.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOCONTEXT</b></dt> 
<dd>no current context</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3).</p>
