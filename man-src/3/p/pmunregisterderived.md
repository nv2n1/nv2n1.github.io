---
title: "pmUnregisterDerived(3)"
name: "pmunregisterderived"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmunregisterderived/"
description: "pmUnregisterDerived – unregister a derived metric"
---

<p><b>pmUnregisterDerived</b> - unregister a derived metric</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmUnregisterDerived(char *<i>name</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Derived metrics provide a way of extending the Performance Metrics Name Space (PMNS) with new metrics defined at the PCP client-side using expressions over the existing performance metrics.</p>
<p>Global derived metrics are created by calling <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) or <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3). Per-context derived metrics are created by calling <b>pmAddDerived</b>(3) or <b>pmAddDerivedMetric</b>(3).</p>
<p><b>pmUnregisterDerived</b> removes the definition of the derived metric <i>name</i> from the set of glabal derived metrics and from every active PMAPI context.</p> <h2>DIAGNOSTICS</h2>
<p>On success, <b>pmUnregisterDerived</b> returns a value greater than or equal to zero being the number of contexts from which <i>name</i> was removed.</p>
<p>Othewise <b>pmUnregisterDerived</b> returns a PMAPI error and the application should call <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3) to retrieve the corresponding error message.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pcpintro/">PCPIntro</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b>pmAddDerived</b>(3), <b>pmAddDerivedMetric</b>(3), <b><a href="/docs/linux/man/3-pmerrstr/">pmErrStr</a></b>(3), <b><a href="/docs/linux/man/3-pmloadderivedconfig/">pmLoadDerivedConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmregisterderived/">pmRegisterDerived</a></b>(3), <b>pmRegisterDerivedMetric</b>(3) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
