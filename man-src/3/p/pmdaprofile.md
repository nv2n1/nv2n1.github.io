---
title: "pmdaprofile(3)"
name: "pmdaprofile"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdaprofile/"
description: "pmdaProfile – update instance profile for PMDA in preparation for the next fetch from PMCD"
---

<p><b>pmdaProfile</b> - update instance profile for PMDA in preparation for the next fetch from PMCD</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaProfile(pmProfile *<i>prof</i>, pmdaExt *<i>pmda</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaProfile</b> is the default callback which handles the receipt of a <b>pmProfile</b> from <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1). A profile describes the instances that <b>pmcd</b> requires in the <b>pmResult</b> structure returned by the next fetch. <b>pmdaProfile</b> simply stores the new profile.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_2</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) and <b><a href="/docs/linux/man/3-pmdafetch/">pmdaFetch</a></b>(3).</p>
