---
title: "pmprintvalue(3)"
name: "pmprintvalue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmprintvalue/"
description: "pmPrintValue – print a performance metric value"
---

<p><b>pmPrintValue</b> - print a performance metric value</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;stdio.h&gt;</b> <br/> #include &lt;pcp/pmapi.h&gt;</p>
<p>void pmPrintValue(FILE *<i>f</i>, <br/> int <i>valfmt</i>, int <i>type</i>, const pmValue *<i>val</i>, int <i>minwidth</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The value of a single performance metric (as identified by <i>val</i>) is printed on the standard I/O stream identified by <i>f</i>.</p>
<p>The value of the performance metric is interpreted according to the format of <i>val</i> as defined by <i>valfmt</i> (from a <i>pmValueSet</i> within a <i>pmResult</i> structure; see <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3)) and the generic description of the metrics type passed in via <i>type</i>.</p>
<p>The value for <i>type</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>The output will be optionally padded to be at least <i>minwidth</i> characters wide.</p>
<p><b>pmPrintValue</b> is most useful for displaying values of performance metrics from <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3) (which returns a set of <i>valfmt</i> and <i>val</i> pairs for each requested metric), based upon the metrics type as returned from <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p> <h2>ENVIRONMENT</h2>
<p>Output of string metric values can be further controlled using <b>PCP_SQUASH_NEWLINES</b>. When set in the environment of the calling process, and the <i>type</i> is set to PM_TYPE_STRING or PM_TYPE_AGGREGATE, then the output value is guaranteed to be free of embedded newline characters. If the given value contained such characters, they will have been replaced by a space before being printed.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmatomstr/">pmAtomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
