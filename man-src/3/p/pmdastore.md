---
title: "pmdastore(3)"
name: "pmdastore"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdastore/"
description: "pmdaStore – store a value into a metric for a PMDA"
---

<p><b>pmdaStore</b> - store a value into a metric for a PMDA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaStore(pmResult *<i>result</i>, pmdaExt *<i>pmda</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaStore</b> is the generic callback for storing a value into a metric. <b>pmdaStore</b> is usually a no-op as, by default, no metrics can be altered. Also, the implementation of a store callback which does permit metrics to be altered by <b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1) is very application dependent.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaStore</b> returns <b>PM_ERR_PERMISSION</b> to indicate that no metrics may be modified.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-pmstore/">pmstore</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) and <b><a href="/docs/linux/man/3-pmstore/">pmStore</a></b>(3).</p>
