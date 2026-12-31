---
title: "pmlookupindomarchive(3)"
name: "pmlookupindomarchive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmlookupindomarchive/"
description: "pmLookupInDomArchive – translate an instance name into an instance identifier"
---

<p><b>pmLookupInDomArchive</b> - translate an instance name into an instance identifier</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLookupInDomArchive(pmInDom <i>indom</i>, const char *<i>name</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Provided the current Performance Metrics Application Programming Interface (PMAPI) context is associated with a set of archives, <b>pmLookupInDomArchive</b> will scan the union of all the instance domain metadata for the instance domain <i>indom</i>, locate the first instance with the external identification given by <i>name</i>, and return the internal instance identifier.</p>
<p>This routine is a specialized version of the more general PMAPI routine <b>pmLookupInDom</b>.</p>
<p>Only the leading non-space characters of <i>name</i> will be used to identify the instance.</p>
<p>The value for the instance domain <i>indom</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p><b>pmLookupInDomArchive</b> will return a positive instance identifier on success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOTARCHIVE</b></dt> 
<dd>the current PMAPI context is not associated with a set of archives</dd> 
<dt><b>PM_ERR_INDOM_LOG</b></dt> 
<dd><i>indom</i> is not a defined instance domain identifier for the set of archives</dd> 
<dt><b>PM_ERR_INST_LOG</b></dt> 
<dd>the external instance <i>name</i> is not known for the instance domain <i>indom</i> in the set of archives</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
