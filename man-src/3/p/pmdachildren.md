---
title: "pmdachildren(3)"
name: "pmdachildren"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmdachildren/"
description: "pmdaChildren – translate a PMID to a set of dynamic performance metric names"
---

<p><b>pmdaChildren</b> - translate a PMID to a set of dynamic performance metric names</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b> <br/> #include &lt;pcp/pmda.h&gt;</p>
<p>int pmdaChildren(char *<i>name</i>, <br/> int <i>traverse</i>, char ***<i>offspring</i>, int **<i>status</i>, pmdaExt *<i>pmda</i>); <br/>
</p>
<p>cc ... -lpcp_pmda -lpcp</p> <h2>DESCRIPTION</h2>
<p>As part of the Performance Metrics Domain Agent (PMDA) API (see <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3)), <b>pmdaChildren</b> is the generic callback for returning dynamic metric names (and their status) that are descendants of <i>name</i>.</p>
<p>Because implementing dynamic performance metrics requires specific PMDA support, and the facility is an optional component of a PMDA (most PMDAs do <b>not</b> support dynamic performance metrics), <b>pmdaChildren</b> is a skeleton implementation that returns <b>PM_ERR_NAME</b>.</p>
<p>A PMDA that supports dynamic performance metrics will provide a private callback that replaces <b>pmdaChildren</b> (by assignment to <i>version.four.children</i> of the <i>pmdaInterface</i> structure) and takes the initial metric <i>name</i> and returns names via <i>offspring</i>[] and the leaf or non-leaf status of each via <i>status</i>[].</p>
<p>If <i>traverse</i> is 0, then the behaviour is akin to <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3) and <i>offspring</i>[] contains the relative name component for the immediate descendants of <i>name.</i></p>
<p>If <i>traverse</i> is 1, then the behaviour is akin to <b><a href="/docs/linux/man/3-pmtraversepmns/">pmTraversePMNS</a></b>(3) and <i>offspring</i>[] contains the absolute names of all dynamic metrics that are decedents of <i>name</i>.</p>
<p>The resulting list of pointers <i>offspring</i> <b>and</b> the string values (the names) that the pointers reference will have been allocated by <b>pmdaChildren</b> with a single call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and the caller of <b>pmdaChildren</b> will call <b>free</b>(<i>offspring</i>) to release the space when it is no longer required. The same holds true for the <i>status</i> array, namely the caller of <b>pmdaChildren</b> will call <b>free</b>(<i>status</i>) to release the space when it is no longer required.</p> <h2>CAVEAT</h2>
<p>The PMDA must be using <b>PMDA_INTERFACE_4</b> or later, as specified in the call to <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3) or <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3).</p> <h2>DIAGNOSTICS</h2>
<p><b>pmdaChildren</b> returns <b>PM_ERR_NAME</b> if the name is not recognized or cannot be translated, otherwise the number of descendent metric names found.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmda/">PMDA</a></b>(3), <b><a href="/docs/linux/man/3-pmdadaemon/">pmdaDaemon</a></b>(3), <b><a href="/docs/linux/man/3-pmdadso/">pmdaDSO</a></b>(3), <b>pmdaMain</b>(3), <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3) and <b><a href="/docs/linux/man/3-pmtraversepmns/">pmTraversePMNS</a></b>(3).</p>
