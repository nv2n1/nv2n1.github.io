---
title: "pmdupcontext(3)"
name: "pmdupcontext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdupcontext/"
description: "pmDupContext – duplicate a PMAPI context"
---

<p><b>pmDupContext</b> - duplicate a PMAPI context</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmDupContext(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>An application using the Performance Metrics Application Programming Interface (PMAPI) may manipulate several concurrent contexts, each associated with a source of performance metrics, e.g. <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) on some host, or a set of archives of performance metrics as created by <b><a href="/docs/linux/man/1-pmlogger/">pmlogger</a></b>(1).</p>
<p>Calling <b>pmDupContext</b> will replicate the current PMAPI context, returning a handle for the new context that may be used with subsequent calls to <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3).</p>
<p>Once created, the duplicated context and the original context have independent existence, and so their instance profiles and collection time (relevant only for archive contexts) may be independently varied.</p>
<p>The newly replicated context becomes the current context.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3) and <b><a href="/docs/linux/man/3-pmusecontext/">pmUseContext</a></b>(3).</p>
