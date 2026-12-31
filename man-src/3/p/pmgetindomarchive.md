---
title: "pmgetindomarchive(3)"
name: "pmgetindomarchive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmgetindomarchive/"
description: "pmGetInDomArchive – get instance identifiers for a performance metrics instance domain"
---

<p><b>pmGetInDomArchive</b> - get instance identifiers for a performance metrics instance domain</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmGetInDomArchive(pmInDom <i>indom</i>, <br/> int **<i>instlist</i>, char ***<i>namelist</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Provided the current Performance Metrics Application Programming Interface (PMAPI) context is associated with a set of archives, <b>pmGetInDomArchive</b> will scan the union of all the instance domain metadata for the instance domain <i>indom</i>, and return via <i>instlist</i> the internal instance identifiers for all instances, and via <i>namelist</i> the full external identifiers for all instances.</p>
<p>This routine is a specialized version of the more general PMAPI routine <b>pmGetInDom</b>.</p>
<p>The number of instances found is returned as the function value (else less than zero to indicate an error).</p>
<p>The value for the instance domain <i>indom</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>The resulting lists of instance identifiers (<i>instlist</i> and <i>namelist</i>), and the names that the elements of <i>namelist</i> point to, will have been allocated by <b>pmGetInDomArchive</b> with two calls to <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the caller to <i>free(instlist)</i> and <i>free(namelist)</i> to release the space when it is no longer required.</p>
<p>When the result of <b>pmGetInDomArchive</b> is less than one, both <i>instlist</i> and <i>namelist</i> are undefined (no space will have been allocated, and so calling <b><a href="/docs/linux/man/3-free/">free</a></b>(3) is a singularly bad idea).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOTARCHIVE</b></dt> 
<dd>the current PMAPI context is not associated with a set of archives</dd> 
<dt><b>PM_ERR_INDOM_LOG</b></dt> 
<dd><i>indom</i> is not a defined instance domain identifier for the set of archives</dd>
</dl> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomarchive/">pmLookupInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
