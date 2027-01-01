---
title: "pmIDStr_r(3)"
name: "pmidstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmidstr_r/"
description: "pmIDStr, pmIDStr_r – convert a performance metric identifier into a string"
---

<p><b>pmIDStr</b>, <b>pmIDStr_r</b> - convert a performance metric identifier into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmIDStr(pmID <i>pmid</i>); <br/> char *pmIDStr_r(pmID <i>pmid</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>For use in error and diagnostic messages, <b>pmIDStr</b> returns a `human readable' version of the specified Performance Metric Identifier (PMID). The <b>pmIDStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 20 bytes.</p>
<p>Internally, a PMID is encoded with three fields: domain, cluster and item. <b>pmIDStr</b> returns a string with each of the fields appearing as decimal numbers, separated by periods.</p>
<p>The string value result from <b>pmIDStr</b> is held in a single static buffer, so the returned value is only valid until the next call to <b>pmIDStr</b>.</p> <h2>NOTES</h2>
<p><b>pmIDStr</b> returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use <b>pmIDStr_r</b> instead.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3), <b>pmSemStr</b>(3), <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
