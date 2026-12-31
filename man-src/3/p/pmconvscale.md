---
title: "pmconvscale(3)"
name: "pmconvscale"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmconvscale/"
description: "pmConvScale – rescale a performance metric value"
---

<p><b>pmConvScale</b> - rescale a performance metric value</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmConvScale(int <i>type</i>, <br/> const pmAtomValue *<i>ival</i>, const pmUnits *<i>iunit</i>, pmAtomValue *<i>oval</i>, const pmUnits *<i>ounit</i>); <br/>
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
<p>The encoding of a performance metric's dimensionality and scale uses a <i>pmUnits</i> structure; see <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3).</p>
<p>Given a performance metric value pointed to by <i>ival</i> multiply it by a scale factor and return the value in <i>oval</i>. The scaling takes place from the units defined by <i>iunit</i> into the units defined by <i>ounit</i>. Both input and output units must have the same dimensionality, i.e. each of the fields <i>dimSpace</i>, <i>dimTime</i>, <i>dimCount</i> and <i>extraUnit</i> must have the same value in both <i>iunit</i> and <i>ounit</i>.</p>
<p>The performance metric type for both input and output values is determined by <i>type</i>, the value for which is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p><b>pmConvScale</b> is most useful when values returned via <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), (and possibly extracted using <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3)) need to be normalized into some canonical scale and units for the purposes of computation.</p>
<p>As a special case, if all components of the dimension are zero, then this is treated as synonymous with a ``count'' dimension of one, and so the ``count'' scale components determine the relative scaling. This accommodates the case where performance metrics are dimensionless, without special case handling on the part of the caller.</p> <h2>DIAGNOSTICS</h2>
<p><b>PM_ERR_CONV</b></p>
<dl> 
 
<dd><i>iunit</i> and <i>ounit</i> have different dimensionality, or have inappropriate <i>type</i></dd>
</dl>
<p><b>PM_ERR_UNIT</b></p>
<dl> 
 
<dd>Inappropriate <i>iunit</i> or <i>ounit</i> parameter</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmatomstr/">pmAtomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3).</p>
