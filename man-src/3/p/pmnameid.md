---
title: "pmnameid(3)"
name: "pmnameid"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnameid/"
description: "pmNameID – translate a PMID to a performance metric name"
---

<p><b>pmNameID</b> - translate a PMID to a performance metric name</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNameID(pmID <i>pmid</i>, char **<i>name</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a Performance Metric Identifier (PMID) via <i>pmid</i>, <b>pmNameID</b> will determine the corresponding metric name, if any, in the Performance Metrics Name Space (PMNS), and return this via <i>name</i>.</p>
<p>If the PMNS contains multiple names associated with the requested PMID, one of these will be returned via <i>name</i>, but there is no way to determine which of the duplicate names this will be. See <b><a href="/docs/linux/man/3-pmnameall/">pmNameAll</a></b>(3) if all of the corresponding names are required.</p>
<p>As of Version 3.10.3 of PCP, duplicate names for the same PMID <b>are</b> allowed in the PMNS, so using <b><a href="/docs/linux/man/3-pmnameall/">pmNameAll</a></b>(3) is recommended over <b>pmNameID</b>.</p>
<p><i>name</i> is a null-byte terminated string, allocated by <b>pmNameID</b> using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3) and it is the caller's responsibility to call <b><a href="/docs/linux/man/3-free/">free</a></b>(3) to release the storage when the value is no longer required.</p>
<p>In the absence of errors, <b>pmNameID</b> returns zero.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd>Failed to access a PMNS for operation. Note that if the application hasn't a priori called <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3) and wants to use the distributed PMNS, then a call to <b>pmNameID</b> must be made after the creation of a context (see <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3)).</dd> 
<dt><b>PM_ERR_PMID</b></dt> 
<dd><i>pmid</i> does not correspond to a defined PMID in the PMNS.</dd> 
<dt><b>PM_ERR_*</b></dt> 
<dd>Other diagnostics are for protocol failures when accessing the distributed PMNS.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildrenstatus/">pmGetChildrenStatus</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmnameall/">pmNameAll</a></b>(3), <b><a href="/docs/linux/man/3-pmnewcontext/">pmNewContext</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
