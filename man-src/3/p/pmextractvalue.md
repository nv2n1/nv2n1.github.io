---
title: "pmextractvalue(3)"
name: "pmextractvalue"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmextractvalue/"
description: "pmExtractValue – extract a performance metric value from a pmResult structure"
---

<p><b>pmExtractValue</b> - extract a performance metric value from a pmResult structure</p> <h2>C SYNOPSIS</h2>
<p><b>#include &lt;pcp/pmapi.h&gt;</b></p>
<p>int pmExtractValue(int <i>valfmt</i>, <br/> const pmValue *<i>ival</i>, int <i>itype</i>, pmAtomValue *<i>oval</i>, int <i>otype</i>); <br/>
</p>
<p>cc ... -lpcp</p> <h2>DESCRIPTION</h2>
<p>The <i>pmValue</i> structure is embedded within the <i>pmResult</i> structure that is used to return one or more performance metrics; see <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3).</p>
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
<p>The routine <b>pmExtractValue</b> provides a convenient mechanism for extracting values from the <i>pmValue</i> part of a <i>pmResult</i> structure, optionally converting the data type, and making the result available to the application programmer.</p>
<p><i>itype</i> defines the data type of the input value held in <i>ival</i> according to the storage format defined by <i>valfmt</i> (see <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3)). <i>otype</i> defines the data type of the result to be placed in <i>oval</i>.</p>
<p>The value for <i>itype</i> is typically extracted from a <i>pmDesc</i> structure, following a call to <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3) for a particular performance metric.</p>
<p>The <i>otype</i> value should be one of the defined <b>PM_TYPE_</b>... values, that have a 1:1 correspondence with the fields in the <i>pmAtomValue</i> union.</p>
<p>Normally the <i>valfmt</i> parameter would be plucked from the same <i>pmResult</i> structure that provides the <i>ival</i> parameter, and if <i>valfmt</i> specifies <b>PM_VAL_INSITU</b>, then the following input types are not allowed, as these cannot be encoded in 32-bits; <b>__int64_t</b>, <b>__uint64_t</b>, <b>double</b>, <b>char *</b> and <b>void *</b> and the corresponding <i>itype</i> values are <b>PM_TYPE_64</b>, <b>PM_TYPE_U64</b>, <b>PM_TYPE_DOUBLE</b>, <b>PM_TYPE_STRING</b>, <b>PM_TYPE_AGGREGATE</b> and <b>PM_TYPE_EVENT</b> (or <b>PM_TYPE_HIGHRES_EVENT</b>) respectively. If <i>valfmt</i> specifies <b>PM_VAL_SPTR</b> or <b>PM_VAL_DPTR</b>, then the value will be extracted from the associated <i>pmValueBlock</i> structure, and the <b>__int32_t</b>, <b>__uint32_t</b> and <b>float</b> options (<i>itype</i> being <b>PM_TYPE_32</b>, <b>PM_TYPE_U32</b> and <b>PM_TYPE_FLOAT</b> respectively) are not allowed, as <b>PM_VAL_INSITU</b> is the appropriate encoding for these.</p>
<p>The following table defines the various possibilities for the type conversion -- the input type (<i>itype</i>) is shown vertically, and the output type (<i>otype</i>) is shown horizontally. Y means the conversion is always acceptable, N means the conversion can never be performed (the function returns <b>PM_ERR_CONV</b>), P means the conversion may lose accuracy (but no error status is returned), T means the result may be subject to high-order truncation (in which case the function returns <b>PM_ERR_TRUNC</b>) and S means the conversion may be impossible due to the sign of the input value (in which case the function returns <b>PM_ERR_SIGN</b>). If an error occurs, the value represented by <i>oval</i> will be zero (or <b>NULL</b>).</p>
<p>No conversion involving the types <b>PM_TYPE_EVENT</b>, <b>PM_TYPE_HIGHRES_EVENT</b> or <b>PM_TYPE_AGGR</b> is supported, and the label ``BLOB'' in the table below covers all three of these types.</p>

<pre>      | 32  |  U32  | 64  |  U64  | FLOAT | DBLE | STRNG | BLOB
======|=====|=======|=====|=======|=======|======|=======|======
32    |  Y  |   S   |  Y  |   S   |   P   |  P   |   Y   |  N
U32   |  T  |   Y   |  Y  |   Y   |   P   |  P   |   Y   |  N
64    |  T  |  T,S  |  Y  |   S   |   P   |  P   |   Y   |  N
U64   |  T  |   T   |  T  |   Y   |   P   |  P   |   Y   |  N
FLOAT | P,T | P,T,S | P,T | P,T,S |   Y   |  Y   |   P   |  N
DBLE  | P,T | P,T,S | P,T | P,T,S |   P   |  Y   |   P   |  N
STRNG |  N  |   N   |  N  |   N   |   N   |  N   |   Y   |  N
BLOB  |  N  |   N   |  N  |   N   |   N   |  N   |   N   |  N</pre>
<p>In the cases where multiple conversion errors could occur, the first encountered error will be notified, and the order of checking is not defined.</p>
<p>If the output conversion is to one of the pointer types, i.e. <i>otype</i> is <b>PM_TYPE_STRING</b> or <b>PM_TYPE_AGGREGATE</b>, then the value buffer will have been allocated by <b><a href="/docs/linux/man/3-pmextractvalue/">pmExtractValue</a></b>(3) using <b><a href="/docs/linux/man/3-malloc/">malloc</a></b>(3), and it is the caller's responsibility to free the space when it is no longer required.</p>
<p>Although this function appears rather complex, it has been constructed to assist the development of performance tools that wish to convert values, whose type is only known via the <i>type</i> field in a <i>pmDesc</i> structure, into a canonical type for local processing. See the <b>pmFetchGroup</b> functions for a simpler alternative.</p> <h2>DIAGNOSTICS</h2>
<p><b>PM_ERR_CONV</b></p>
<dl> 
 
<dd>Impossible conversion, marked by N in above table</dd>
</dl>
<p><b>PM_ERR_TRUNC</b></p>
<dl> 
 
<dd>High-order truncation occurred</dd>
</dl>
<p><b>PM_ERR_SIGN</b></p>
<dl> 
 
<dd>Conversion of negative value to unsigned type attempted</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-pmapi/">PMAPI</a></b>(3), <b><a href="/docs/linux/man/3-pmatomstr/">pmAtomStr</a></b>(3), <b><a href="/docs/linux/man/3-pmconvscale/">pmConvScale</a></b>(3), <b><a href="/docs/linux/man/3-pmfetch/">pmFetch</a></b>(3), <b>pmFetchGroup</b>(3), <b><a href="/docs/linux/man/3-pmlookupdesc/">pmLookupDesc</a></b>(3), <b><a href="/docs/linux/man/3-pmprintvalue/">pmPrintValue</a></b>(3), <b><a href="/docs/linux/man/3-pmtypestr/">pmTypeStr</a></b>(3), <b><a href="/docs/linux/man/3-pmunitsstr/">pmUnitsStr</a></b>(3) and <b><a href="/docs/linux/man/3-pmunpackeventrecords/">pmUnpackEventRecords</a></b>(3).</p>
