---
title: "pmdadesc(3)"
name: "pmdadesc"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdadesc/"
description: "pmdaDesc – get the description of a metric from a PMDA"
---

<p><b>pmdaDesc</b> - get the description of a metric from a PMDA</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaDesc(pmID <i>pmid</i>, pmDesc *<i>desc</i>, pmdaExt *<i>pmda</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p><b>pmdaDesc</b> uses the standard <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3) data structures to return the <b>pmDesc</b> description in <i>desc</i> for the metric identified by <i>pmid</i>.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p>If the <i>pmid</i> does not correspond to any metric supported by this PMDA, <b>pmdaDesc</b> returns <b>PM_ERR_PMID</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) and <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
