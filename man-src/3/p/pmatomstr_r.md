---
title: "pmAtomStr_r(3)"
name: "pmatomstr_r"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmatomstr_r/"
description: "pmAtomStr, pmAtomStr_r – convert a performance metric value into a string"
---

<p><b>pmAtomStr</b>, <b>pmAtomStr_r</b> - convert a performance metric value into a string</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>const char *pmAtomStr(const pmAtomValue *<i>avp</i>, int <i>type</i>); <br/> char *pmAtomStr_r(const pmAtomValue *<i>avp</i>, <br/> int <i>type</i>, char *<i>buf</i>, int <i>buflen</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>All performance metric values may be encoded in a <i>pmAtomValue</i> union, defined as follows;</p>

<pre>typedef union {
    __int32_t    l;     /* 32-bit signed */
    __uint32_t   ul;    /* 32-bit unsigned */
    __int64_t    ll;    /* 64-bit signed */
    __uint64_t   ull;   /* 64-bit unsigned */
    float        f;     /* 32-bit floating point */
    double       d;     /* 64-bit floating point */
    char         *cp;   /* char ptr */
    pmValueBlock *vbp;  /* pmValueBlock ptr */
} pmAtomValue;
</pre>
<p>Given the performance metric value pointed to by <i>avp</i>, and a performance metric type defined by <i>type</i>, <b>pmAtomStr</b> will generate the corresponding metric value as a string, suitable for diagnostic or report output. The <b>pmAtomStr_r</b> function does the same, but stores the result in a user-supplied buffer <i>buf</i> of length <i>buflen</i>, which should have room for at least 80 bytes.</p>
<p>The value for <i>type</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>If the <i>type</i> is <b>PM_TYPE_STRING</b> values longer than 38 characters will be truncated after 34 characters, and truncation shown with ellipsis ``...'' at the end of the value.</p>
<p>If the <i>type</i> is <b>PM_TYPE_AGGREGATE</b> then up to the first three 32-bit words are displayed as hexadecimal values.</p>
<p>If the <i>type</i> is <b>PM_TYPE_EVENT</b> then a summary of the number of event records found in the value is generated.</p>
<p>The return value from <b>pmAtomStr</b> is held in a single static buffer, so the returned value is only valid until the next call to <b>pmAtomStr</b>.</p> <h2>NOTES</h2>
<p><b>pmAtomStr</b> returns a pointer to a static buffer and hence is not thread-safe. Multi-threaded applications should use <b>pmAtomStr_r</b> instead.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
