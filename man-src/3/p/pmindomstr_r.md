---
title: "pmInDomStr_r(3)"
name: "pmindomstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmindomstr_r/"
description: "pmInDomStr, pmInDomStr_r – convert a performance metric instance domain identifier into a string"
---

<p><b>pmInDomStr</b>, <b>pmInDomStr_r</b> - convert a performance metric instance domain identifier into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmInDomStr(pmInDom <i>indom</i>); <br/> char *pmInDomStr_r(pmInDom <i>indom</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>For use in error and diagnostic messages, <b>pmInDomStr</b> return a 'human readable' version of the specified instance domain identifier. The <b>pmInDomStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 20 bytes.</p>
<p>The value for the instance domain <i>indom</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>Internally, an instance domain identifier is encoded with two fields: domain and serial.</p>
<p><b>pmInDomStr</b> returns a string with each of the fields appearing as decimal numbers, separated by periods.</p>
<p>The string value returned by <b>pmInDomStr</b> is held in a single static buffer, so the returned value is only valid until the next call to <b>pmInDomStr</b>.</p> <h2>NOTES</h2>
<p><b>pmInDomStr</b> returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use <b>pmInDomStr_r</b> instead.</p> <h2>PCP ENVIRONMENT</h2>
<p>Environment variables with the prefix <b>PCP_</b> are used to parameterize the file and directory names used by PCP. On each installation, the file <i>/etc/pcp.conf</i> contains the local values for these variables. The <b>$PCP_CONF</b> variable may be used to specify an alternative configuration file, as described in <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5). Values for these variables may be obtained programmatically using the <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3) function.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmgetconfig/">pmGetConfig</a></b>(3), <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3), <b>pmSemStr</b>(3), <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/5-pcp-conf/">pcp.conf</a></b>(5) and <b><a href="/docs/linux/man/5-pcp-env/">pcp.env</a></b>(5).</p>
