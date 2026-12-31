---
title: "pmlookuptext(3)"
name: "pmlookuptext"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmlookuptext/"
description: "pmLookupText – return text describing a performance metric"
---

<p><b>pmLookupText</b> - return text describing a performance metric</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmLookupText(pmID <i>pmid</i>, int <i>level</i>, char **<i>buffer</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Retrieve descriptive text about the performance metric identified by <i>pmid</i>.</p>
<p>The argument <i>level</i> should be either <b>PM_TEXT_ONELINE</b> for a one-line summary, else <b>PM_TEXT_HELP</b> for a more verbose description, suited to a help dialog.</p>
<p>The space pointed to by <i>buffer</i> will have been allocated in <b>pmLookupText</b> with <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the responsibility of the caller to <b><a href="/docs/linux/man/3-free/">free</a></b>(3) the space when it is no longer required.</p>
<p><b>pmLookupText</b> returns zero on success.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>PM_ERR_NOTHOST</b></dt> 
<dd>For archives created with versions of PCP prior to 4.0, if the current PMAPI context is an archive (help and one-line text was previously not maintained in the archives)</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-chkhelp/">chkhelp</a></b>(1), <b><a href="/docs/linux/man/1-newhelp/">newhelp</a></b>(1), <b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b>pmLookupLabels(3),</b> <b><a href="/docs/linux/man/3-pmlookupindomtext/">pmLookupInDomText</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
