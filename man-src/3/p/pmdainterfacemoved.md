---
title: "pmdainterfacemoved(3)"
name: "pmdainterfacemoved"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdainterfacemoved/"
description: "pmdaInterfaceMoved – reset internal state of a pmdaInterface structure"
---

<p><b>pmdaInterfaceMoved</b> - reset internal state of a <i>pmdaInterface</i> structure</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>void pmdaInterfaceMoved(pmdaInterface *<i>dispatch</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>After a call to either <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) to initialize the <b>pmdaInterface</b> structure, if the caller needs to relocate or move the structure for any reason then <b>pmdaInterfaceMoved</b> needs to be called with the new base address of the <i>pmdaInterface</i> routine as specified by <i>dispatch</i>.</p>
<p><b>pmdaInterfaceMoved</b> will re-establish the internal integrity of the <i>pmdaInterface</i> structure at the new location before any other routine in <i>libpcp_pmda</i> called.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3) and <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3).</p>
