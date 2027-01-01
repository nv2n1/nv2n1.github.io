---
title: "pmPrintDesc(3)"
name: "pmprintdesc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmprintdesc/"
description: "pmPrintDesc – print a metric descriptor"
---

<p><b>pmPrintDesc</b> - print a metric descriptor</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>void pmPrintDesc(FILE *<i>f</i>, const pmDesc *<i>desc</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Display all the fields of the Performance Metrics Descriptor <i>desc</i> on the output stream <i>f</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
