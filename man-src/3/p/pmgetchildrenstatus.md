---
title: "pmgetchildrenstatus(3)"
name: "pmgetchildrenstatus"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetchildrenstatus/"
description: "pmGetChildrenStatus – return the descendent nodes of a PMNS node and their respective status"
---

<p><b>pmGetChildrenStatus</b> - return the descendent nodes of a PMNS node and their respective status</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetChildrenStatus(const char *<i>name</i>, <br/> char ***<i>offspring</i>, int **<i>status</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a fully qualified pathname to a node in the current Performance Metrics Name Space (PMNS), as identified by <i>name</i>, <b>pmGetChildrenStatus</b> returns via <i>offspring</i> a list of the relative names of all of the immediate descendent nodes of <i>name</i> in the current PMNS.</p>
<p>As a special case, if <i>name</i> is an empty string (i.e.<b>&quot;&quot;</b>), the immediate descendants of the root node in the PMNS will be returned.</p>
<p>If <i>status</i> is not NULL, then <b>pmGetChildrenStatus</b> will also return the status of each child via <i>status.</i> The status will refer to either a leaf node (with value <b>PMNS_LEAF_STATUS</b>) or a non-leaf node (with value <b>PMNS_NONLEAF_STATUS</b>).</p>
<p>Normally, <b>pmGetChildrenStatus</b> will return the number of descendent names discovered, else a value less than zero for an error. The value zero indicates that <i>name</i> is a valid metric name, i.e. is associated with a leaf node in the PMNS.</p>
<p>The resulting list of pointers <i>offspring</i> <b>and</b> the values (the relative names) that the pointers reference will have been allocated by <b>pmGetChildrenStatus</b> with a single call to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the <b>pmGetChildrenStatus</b> caller to <b>free</b>(<i>offspring</i>) to release the space when it is no longer required. The same holds true for the <i>status</i> array.</p>
<p>When an error occurs, or <i>name</i> is a leaf node (i.e. the result of <b>pmGetChildrenStatus</b> is less than one), both <i>offspring</i> and <i>status</i> are undefined (no space will have been allocated and so calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) is a singularly bad idea).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOPMNS</b></dt> 
<dd>Failed to access a PMNS for operation. Note that if the application hasn't a priori called <a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a>(3) and wants to use the distributed PMNS, then a call to <b>pmGetChildrenStatus</b> must be made inside a current context.</dd> 
<dt><b>PM_ERR_NAME</b></dt> 
<dd>The pathname <i>name</i> is not valid in the current PMNS</dd> 
<dt><b>PM_ERR_*</b></dt> 
<dd>Other diagnostics are for protocol failures when accessing the distributed PMNS.</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetchildren/">pmGetChildren</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmloadasciinamespace/">pmLoadASCIINameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmloadnamespace/">pmLoadNameSpace</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupname/">pmLookupName</a></b>(3), <b><a href="/docs/linux/man/3-pmnameid/">pmNameID</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5), <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5) and <b><a href="/docs/linux/man/5-pmns/">PMNS</a></b>(5).</p>
