---
title: "pmUnitsStr_r(3)"
name: "pmunitsstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmunitsstr_r/"
description: "pmUnitsStr, pmUnitsStr_r – convert a performance metric's units into a string"
---

<p><b>pmUnitsStr</b>, <b>pmUnitsStr_r - convert a performance metric's units into a string</b></p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmUnitsStr(const pmUnits *<i>pu</i>); <br/> char *pmUnitsStr_r(const pmUnits *<i>pu</i>, char *<i>buf</i>, int <i>buflen</i>);</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The encoding of a performance metric's dimensionality and scale uses a <i>pmUnits</i> structure; see <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
<p>As an aid to labeling graphs and tables, or for error messages, <b>pmUnitsStr</b> will take a dimension and scale specification as per <i>pu</i>, and return the corresponding text string. The <b>pmUnitsStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 60 bytes. If <i>buflen</i> is less than 60 then <b>pmUnitsStr_r</b> returns <b>NULL</b> and <i>buf</i> is not changed.</p>
<p>For example <i>{1, -2, 0, PM_SPACE_MBYTE, PM_TIME_SEC, 0}</i>, as the value of <i>*pu</i> gives the result string <i>Mbyte / sec^2</i>.</p>
<p>The string value result from <b>pmUnitsStr</b> is held in a single static buffer, so the returned value is only valid until the next call to <b>pmUnitsStr</b>.</p>
<p>If the ``count'' dimension is non-zero, and the ``count'' scale is not zero, then the text string will include a decimal scaling factor, e.g. <i>count x 10^6</i>.</p>
<p>As a special case, if all components of the dimension are zero, then the ``count'' scale is used to produce the text. If this scale is zero the result is an empty string, otherwise the result is of the form <i>x1 0^2</i>.</p> <h2>NOTES</h2>
<p><b>pmUnitsStr</b> returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use <b>pmUnitsStr_r</b> instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmatomstr/">pmAtomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3), <b><a href="/docs/linux/man/3-pmidstr/">pmIDStr</a></b>(3), <b><a href="/docs/linux/man/3-pmindomstr/">pmInDomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3), <b>pmSemStr</b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
