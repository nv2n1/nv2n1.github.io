---
title: "pmdestroycontext(3)"
name: "pmdestroycontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdestroycontext/"
description: "pmDestroyContext – destroy a PMAPI context"
---

<p><b>pmDestroyContext</b> - destroy a PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmDestroyContext(int <i>handle</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on some host, or an archive of performance metrics as created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p><b>pmDestroyContext</b> destroys the PMAPI context identified by <i>handle</i>. Typically this would imply some termination of a connection to a PMCD or closing an archive file, and orderly clean-up.</p>
<p>The context must have been previously created using <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) or <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3).</p>
<p>On success, <b>pmDestroyContext</b> returns zero. If <i>handle</i> was the current PMAPI context, then the current context becomes undefined. This means the application must explicitly re-establish a valid PMAPI context with <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3), or create a new context with <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) or <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), before the next PMAPI operation that requires a PMAPI context.</p> <h2>DIAGNOSTICS</h2>
<p><b>PM_ERR_NOCONTEXT</b></p>
<dl> 
 
<dd><i>handle</i> does not identify a valid PMAPI context</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmwhichcontext/">pmWhichContext</a></b>(3).</p>
