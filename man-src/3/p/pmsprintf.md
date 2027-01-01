---
title: "pmsprintf(3)"
name: "pmsprintf"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsprintf/"
description: "pmsprintf – formatted string conversion"
---

<p><b>pmsprintf</b> - formatted string conversion</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmsprintf(char *<i>str</i>, <br/> size_t <i>size</i>, const char *<i>fmt</i>, ... /*<i>args</i>*/); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Safe string formatting interface that wraps the <b><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></b>(3) call.</p>
<p>It differs primarily in that <b>pmsprintf</b> guarantees that the output buffer <i>str</i> will be null-terminated even when the provided buffer <i>size</i> is insufficient to contain the formatted string. In this case a null-terminated truncated string will be returned in <i>str</i>.</p>
<p>In the case of a failure in the underlying <i>vsnprintf</i> interface, a null-terminated empty string will be returned in <i>str</i>, and the return value will be zero.</p> <h2>DIAGNOSTICS</h2>
<p>On successful completion, <b>pmsprintf</b> returns the number of characters written to the supplied buffer, not including the null terminator.</p>
<p>The return code is always zero or more, never negative.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-vsnprintf/">vsnprintf</a></b>(3), <b>pmprintf</b>(3) and <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3).</p>
