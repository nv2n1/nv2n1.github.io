---
title: "pmdaname(3)"
name: "pmdaname"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdaname/"
description: "pmdaName – translate a PMID to a set of dynamic performance metric names"
---

<p><b>pmdaName</b> - translate a PMID to a set of dynamic performance metric names</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaName(pmID <i>pmid</i>, char ***<i>nameset</i>, pmdaExt *<i>pmda</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaName</b> is the generic callback for translating a <i>pmid</i> into one or more dynamic metric names (<i>nameset</i>).</p>
<p>Because implementing dynamic performance metrics requires specific PMDA support, and the facility is an optional component of a PMDA (most PMDAs do <b>not</b> support dynamic performance metrics), <b>pmdaName</b> is a skeleton implementation that returns <b>PM_ERR_NAME</b>.</p>
<p>A PMDA that supports dynamic performance metrics will provide a private callback that replaces <b>pmdaName</b> (by assignment to <i>version.four.name</i> of the <i>pmdaInterface</i> structure) and implements the translation from a <i>pmid</i> to a set of dynamic performance metric names returned via <i>nameset</i>. The behaviour, return values and memory allocation rules for <i>nameset</i> are the same as for <b><a href="/docs/linux/man/3-pmnameall/">pmNameAll</a></b>(3).</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_4</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaName</b> returns <b>PM_ERR_PMID</b> if the name is not recognized or cannot be translated, otherwise the number of metric names found (most commonly 1).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b>pmdaMain</b>(3), <b><a href="/docs/linux/man/3-pmnameall/">pmNameAll</a></b>(3) and <b><a href="/docs/linux/man/3-pmnameid/">pmNameID</a></b>(3).</p>
