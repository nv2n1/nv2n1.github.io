---
title: "pmnameindomarchive(3)"
name: "pmnameindomarchive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnameindomarchive/"
description: "pmNameInDomArchive – translate an instance identifier into an instance name"
---

<p><b>pmNameInDomArchive</b> - translate an instance identifier into an instance name</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNameInDomArchive(pmInDom <i>indom</i>, <br/> int <i>inst</i>, char **<i>name</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Provided that the current Performance Metrics Application Programming Interface (PMAPI) context is associated with a set of archives, <b>pmNameInDomArchive</b> will scan the union of all the instance domain metadata for the instance domain <i>indom</i>, locate the first instance with the internal instance identifier given by <i>inst</i>, and return the full external instance identification via <i>name</i>.</p>
<p>This routine is a specialized version of the more general PMAPI routine <b>pmNameInDom</b>.</p>
<p>The value for the instance domain <i>indom</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>The space for the value of <i>name</i> will have been allocated in <b>pmNameInDomArchive</b> with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the caller to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the space when it is no longer required.</p>
<p><b>pmNameInDomArchive</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOTARCHIVE</b></dt> 
<dd>the current PMAPI context is not associated with a set of archives</dd> 
<dt><b>PM_ERR_INDOM_LOG</b></dt> 
<dd><i>indom</i> is not a defined instance domain identifier for the set of archives</dd> 
<dt><b>PM_ERR_INST_LOG</b></dt> 
<dd>the instance identifier <i>inst</i> is not known for the instance domain <i>indom</i> in the set of archives</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindomarchive/">pmGetInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindomarchive/">pmLookupInDomArchive</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindom/">pmNameInDom</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
