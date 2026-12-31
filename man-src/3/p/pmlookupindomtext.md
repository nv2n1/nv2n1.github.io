---
title: "pmlookupindomtext(3)"
name: "pmlookupindomtext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmlookupindomtext/"
description: "pmLookupInDomText – return text describing a performance metrics instance domain"
---

<p><b>pmLookupInDomText</b> - return text describing a performance metrics instance domain</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLookupInDomText(pmInDom <i>indom</i>, <br/> int <i>level</i>, char **<i>buffer</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Retrieve descriptive text about the performance metrics instance domain identified by <i>indom</i>.</p>
<p>The value for the instance domain <i>indom</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>The argument <i>level</i> should be <b>PM_TEXT_ONELINE</b> for a one-line summary, else <b>PM_TEXT_HELP</b> for a more verbose description, suited to a help dialog.</p>
<p>The space pointed to by <i>buffer</i> will have been allocated in <b>pmLookupInDomText</b> with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the caller to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the space when it is no longer required.</p>
<p><b>pmLookupInDomText</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOTHOST</b></dt> 
<dd>For archives created with versions of PCP prior to 4.0, if the current PMAPI context is an archive (help and one-line text was previously not maintained in the archives)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chkhelp/">chkhelp</a></b>(1), <b><a href="/docs/linux/man/1-newhelp/">newhelp</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b>pmLookupLabels</b>(3), <b><a href="/docs/linux/man/3-pmlookuptext/">pmLookupText</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
