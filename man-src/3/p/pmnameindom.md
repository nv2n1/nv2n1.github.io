---
title: "pmnameindom(3)"
name: "pmnameindom"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmnameindom/"
description: "pmNameInDom – translate an instance identifier into an instance name"
---

<p><b>pmNameInDom</b> - translate an instance identifier into an instance name</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmNameInDom(pmInDom <i>indom</i>, int <i>inst</i>, char **<i>name</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>For the instance domain <i>indom</i>, in the current Performance Metrics Application Programming Interface (PMAPI) context, locate the instance with the internal instance identifier given by <i>inst</i>, and return the full external instance identification via <i>name</i>.</p>
<p>The value for the instance domain <i>indom</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>The space for the value of <i>name</i> will have been allocated in <b>pmNameInDom</b> with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the caller to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the space when it is no longer required.</p>
<p><b>pmNameInDom</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_INDOM</b></dt> 
<dd><i>indom</i> is not a valid instance domain identifier</dd> 
<dt><b>PM_ERR_INST</b></dt> 
<dd>The instance identifier <i>inst</i> is not known for the instance domain <i>indom</i> in the current PMAPI context</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmgetindom/">pmGetInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupindom/">pmLookupInDom</a></b>(3), <b><a href="/docs/linux/man/3-pmnameindomarchive/">pmNameInDomArchive</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
