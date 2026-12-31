---
title: "pmnameall(3)"
name: "pmnameall"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnameall/"
description: "pmNameAll – translate a PMID to a set of performance metric names"
---

<p><b>pmNameAll</b> - translate a PMID to a set of performance metric names</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNameAll(pmID <i>pmid</i>, char ***<i>nameset</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a Performance Metric Identifier (PMID) via <i>pmid</i>, <b>pmNameAll</b> will determine all the corresponding metric names, if any, in the Performance Metrics Name Space (PMNS), and return these via <i>nameset</i>.</p>
<p>The resulting list of pointers <i>nameset</i> <b>and</b> the values (the relative names) that the pointers reference will have been allocated by <b>pmNameAll</b> with a single call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the <b>pmNameAll</b> caller to use <i>free(nameset)</i> to release the space when it is no longer required.</p>
<p>In the absence of errors, <b>pmNameAll</b> returns the number of names in <i>nameset</i>.</p>
<p>For many examples of a PMNS, there will be a 1:1 mapping between a name and a PMID, and under these circumstances, <b><a href="/docs/linux/man/3-pmnameid/">pmNameID</a></b>(3) provides a slightly simpler interface in the absence of duplicate names for a particular PMID.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd>Failed to access a PMNS for operation. Note that if the application hasn't a priori called <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) and wants to use the distributed PMNS, then a call to <b>pmNameAll</b> must be made after the creation of a context (see <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3)).</dd> 
<dt><b>PM_ERR_PMID</b></dt> 
<dd><i>pmid</i> does not correspond to a defined PMID in the PMNS.</dd> 
<dt><b>PM_ERR_*</b></dt> 
<dd>Other diagnostics are for protocol failures when accessing the distributed PMNS.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildrenstatus/">pmGetChildrenStatus</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmnameid/">pmNameID</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
