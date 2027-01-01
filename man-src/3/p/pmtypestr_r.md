---
title: "pmTypeStr_r(3)"
name: "pmtypestr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmtypestr_r/"
description: "pmTypeStr, pmTypeStr_r – convert a performance metric type into a string"
---

<p><b>pmTypeStr</b>, <b>pmTypeStr_r</b> - convert a performance metric type into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmTypeStr(int <i>type</i>); <br/> char *pmTypeStr_r(int <i>type</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a performance metric <i>type</i>, <b>pmTypeStr</b> produces a terse ASCII equivalent, appropriate for use in error and diagnostic messages. The <b>pmTypeStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 20 bytes.</p>
<p>The value for <i>type</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>Examples are <b>32</b> (for <i>type</i> equals <b>PM_TYPE_32</b>), <b>U64</b> (for <i>type</i> equals <b>PM_TYPE_U64</b>), <b>STRING</b> (for <i>type</i> equals <b>PM_TYPE_STRING</b>), etc.</p> <h2>NOTES</h2>
<p>Both of these functions are safe to call from threaded contexts.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmatomstr/">pmAtomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3), <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3), <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3), <b>pmSemStr</b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
