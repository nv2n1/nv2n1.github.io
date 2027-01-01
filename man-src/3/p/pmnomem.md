---
title: "pmNoMem(3)"
name: "pmnomem"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnomem/"
description: "pmNoMem – report out of memory conditions"
---

<p><b>pmNoMem</b> - report out of memory conditions</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmNoMem(const char *<i>where</i>, size_t <i>size</i>, int <i>fatal</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmNoMem</b> is a convenience method that may be used when <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) or a related memory allocation service fails.</p>
<p>A standard message is emitted using <b>pmNotifyErr</b>(3) with <i>where</i> used as a message prefix and the failing allocation <i>size</i> is also reported.</p>
<p>If <i>fatal</i> is zero (and <b>PM_RECOV_ERR</b> is zero), <b>pmNoMem</b> returns (the allocation failure is assumed to be recoverable by the caller), else (and <b>PM_FATAL_ERR</b> is a good value to use in this case) <b><a href="/docs/linux/man/2-exit/">exit</a></b>(2) is called with an argument of 1.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-exit/">exit</a></b>(2), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b>pmNotifyErr</b>(3).</p>
