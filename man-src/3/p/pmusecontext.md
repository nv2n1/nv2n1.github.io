---
title: "pmusecontext(3)"
name: "pmusecontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmusecontext/"
description: "pmUseContext – change current PMAPI context"
---

<p><b>pmUseContext</b> - change current PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmUseContext(int <i>handle</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on some host, or an archive of performance metrics as created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>Calling <b>pmUseContext</b> causes the current PMAPI context to be set to the context identified by <i>handle</i>. The value of <i>handle</i> must be one returned from an earlier call to <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) or <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3).</p>
<p>Below the PMAPI, all contexts used by an application are saved in their most recently modified state, so <b>pmUseContext</b> restores the context to the state it was in the last time the context was used, not the state of the context when it was established.</p> <h2>DIAGNOSTICS</h2>
<p><b>PM_ERR_NOCONTEXT</b></p>
<dl> 
 
<dd><i>handle</i> does not identify a valid PMAPI context</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmdestroycontext/">pmDestroyContext</a></b>(3), <b><a href="/docs/linux/man/3-pmdupcontext/">pmDupContext</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmwhichcontext/">pmWhichContext</a></b>(3).</p>
