---
title: "pmderivederrstr(3)"
name: "pmderivederrstr"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmderivederrstr/"
description: "pmDerivedErrStr – return error message from failure to parse derived metric definition"
---

<p><b>pmDerivedErrStr</b> - return error message from failure to parse derived metric definition</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>char *pmDerivedErrStr(void);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>When <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3) is called to add a new derived metric definition and an error occurs, <b>pmDerivedErrStr</b> may be called to return the associated error message.</p>
<p>The <b>pmRegisterDerivedMetric</b> interface provides a convenience wrapper around both <b>pmRegisterDerived</b> and <b>pmDerivedErrStr</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3) and <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3).</p>
