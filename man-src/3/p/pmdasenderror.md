---
title: "pmdaSendError(3)"
name: "pmdasenderror"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdasenderror/"
description: "pmdaSendError – send an error PDU to PMCD"
---

<p><b>pmdaSendError</b> - send an error PDU to PMCD</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>void pmdaSendError(pmdaInterface *<i>dispatch</i>, int <i>err</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>PYTHON SYNOPSIS</h2>
<p><b>from pcp.pmda import PMDA</b> <br/> PMDA.pmda_notready() <br/> PMDA.pmda_ready()</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), this routine allows a PMDA to send an error PDU to PMCD. There is presently only one use for this - so the PMDA can inform PMCD that it is ready (or not ready) to process requests.</p>
<p>The protocol details are described in <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1) and <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), but basically if a PMDA starts in the <i>notready</i> state (as may be specified in <b>pmcd.conf</b>, see <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1)) then PMCD will not send it any requests until the PMDA sends an <b>PM_ERR_PMDAREADY</b> error PDU using this function. This is used by a PMDA that may have a long startup time, e.g. to process a large configuration file or similar.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/1-pmcd/">pmcd</a></b>(1), and <b><a href="/docs/linux/man/1-pmdaopenmetrics/">pmdaopenmetrics</a></b>(1).</p>
