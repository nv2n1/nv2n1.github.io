---
title: "pmfreeresult(3)"
name: "pmfreeresult"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmfreeresult/"
description: "pmFreeResult – release storage allocated for performance metrics values"
---

<p><b>pmFreeResult</b> - release storage allocated for performance metrics values</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmFreeResult(pmResult *<i>result</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The variable sized results returned by <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) are allocated below the Performance Metrics Application Programming Interface (PMAPI) using a combination of dynamic (i.e. <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3)) and specialized allocation strategies.</p>
<p>Applications should call <b>pmFreeResult</b> to release the storage previously allocated for <i>result</i> by <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), when the application no longer requires access to the <i>pmResult</i> structure.</p>
<p>Under <b>no</b> circumstances should an application use <i>free(result)</i> to release storage previously allocated for a <i>pmResult</i> by <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3).</p> <h2>COMPATIBILITY</h2>
<p>Prior to PCP 7.0 the <i>timestamp</i> field in the pmResult struct was a struct timeval. To support PMAPI transition, the old interface and semantics can be used if applications are recompiled with <b>-DPMAPI_VERSION=2</b>.</p>
<p>For a time in PCP 6.x there was a routine with the same semantics as the current <b>pmFreeResult</b> called <b>pmFreeHighResResult</b> although this is now deprecated and compile-time support for <b>pmFreeHighResResult</b> will be removed in a future release.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3).</p>
