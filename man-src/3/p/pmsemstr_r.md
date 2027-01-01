---
title: "pmSemStr_r(3)"
name: "pmsemstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmsemstr_r/"
description: "pmSemStr, pmSemStr_r – convert a performance metric semantic into a string"
---

<p><b>pmSemStr</b>, <b>pmSemStr_r</b> - convert a performance metric semantic into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmSemStr(int <i>sem</i>); <br/> char *pmSemStr_r(int <i>sem</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>Given a performance metric <i>semantic</i>, <b>pmSemStr</b> produces a terse ASCII equivalent, appropriate for use in error and diagnostic messages. The <b>pmSemStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 20 bytes.</p>
<p>The value for <i>sem</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>Examples are <b>counter</b> (for <i>sem</i> equals <b>PM_SEM_COUNTER</b>), <b>discrete</b> (for <i>sem</i> equals <b>PM_SEM_DISCRETE</b>), <b>instant</b> (for <i>sem</i> equals <b>PM_SEM_INSTANT</b>), etc.</p> <h2>NOTES</h2>
<p>Both of these routines are safe to call from threaded applications.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmatomstr/">pmAtomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3), <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3), <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
