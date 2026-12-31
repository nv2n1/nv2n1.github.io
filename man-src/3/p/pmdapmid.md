---
title: "pmdapmid(3)"
name: "pmdapmid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdapmid/"
description: "pmdaPMID – translate a dynamic performance metric name into a PMID"
---

<p><b>pmdaPMID</b> - translate a dynamic performance metric name into a PMID</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaPMID(char *<i>name</i>, pmID *<i>pmid</i>, pmdaExt *<i>pmda</i>);</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaPMID</b> is the generic callback for translating a dynamic metric <i>name</i> into a PMID (<i>pmid</i>).</p>
<p>Because implementing dynamic performance metrics requires specific PMDA support, and the facility is an optional component of a PMDA (most PMDAs do <b>not</b> support dynamic performance metrics), <b>pmdaPMID</b> is a skeleton implementation that returns <b>PM_ERR_NAME</b>.</p>
<p>A PMDA that supports dynamic performance metrics will provide a private callback that replaces <b>pmdaPMID</b> (by assignment to <i>version.four.pmid</i> of the <i>pmdaInterface</i> structure) and implements the translation from a dynamic performance metric <i>name</i> into the associated <i>pmid</i>.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_4</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaPMID</b> returns <b>PM_ERR_NAME</b> if the name is not recognized or cannot be translated, else returns 0.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b>pmdaMain</b>(3) and <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3).</p>
