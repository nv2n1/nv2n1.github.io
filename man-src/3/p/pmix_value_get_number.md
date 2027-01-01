---
title: "PMIx_Value_get_number(3)"
name: "pmix_value_get_number"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pmix_value_get_number/"
description: "PMIx_Value_get_number – Extract a numerical value from a pmix_value_t"
---

<p><i>PMIx_Value_get_number</i> – Extract a numerical value from a <b>pmix_value_t</b></p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;pmix.h&gt;
pmix_status_t PMIx_Value_get_number(const pmix_value_t *val,
                                    void *dest,
                                    pmix_data_type_t type;</code></pre><h3>Python Syntax</h3><p>No Python equivalent - the pmix_value_t equivalent in Python is a dictionary containing a value and type field. It is therefore unnecessary to provide an equivalent function.</p><h2>INPUT PARAMETERS</h2> <ul> <li><b>val</b>: Pointer to a pmix_value_t(5) struct containing the numerical value to be extracted. Note that the provided struct will not be altered in any way</li> <li><b>data</b>: Pointer to the location where the data value is to be returned</li> <li><b>type</b>: Expected PMIx datatype of the extracted value</li>
</ul><h2>DESCRIPTION</h2>
<p>The <i>PMIx_Value_get_number</i> function compares the datatype provided with the datatype found in the given <i>val</i>, taking one of the following actions:</p> <ul> <li>If either the datatype in <i>val</i> or the datatype provided by the caller is not numeric, then a <b>PMIX_ERR_BAD_PARAM</b> error will be returned.</li> <li>If the two datatypes match, then the value stored in the <b>pmix_value_t</b> will be returned in the storage pointed to by <i>data</i>.</li> <li>If the data stored in <i>val</i> is numeric but of a different datatype than the one given, then:</li>
</ul> <ul> <li>if the data in <i>val</i> differs in sign from that provided by the caller (e.g., if <i>val</i> contains a negative number and the caller specified <b>PMIX_UINT32</b>), then the <b>PMIX_ERR_CHANGE_SIGN</b> error will be returned</li> <li>if the data in <i>val</i> can fit into the specified datatype, then the the data shall be returned. For example, if the datatype in <i>val</i> is <b>PMIX_INT32</b> but the datatype provided by the caller is <b>PMIX_INT8</b>, the value will be returned if the numeric value is within the range of an 8-bit integer</li> <li>if the data in <i>val</i> is a floating point (either <i>float</i> or <i>double</i>) value, but the caller specifies a non-floating point datatype, the value will be returned in the caller’s storage if it fits within the range of that integer type - the value will be cast to the matching type before being returned. Note that any fractional portion of the value is lost. If the value lies outside the range of the integer type, then the <b>PMIX_ERR_LOST_PRECISION</b> error will be returned</li>
</ul>
<p><b>Note:</b></p> <p>The caller must provide backing memory for the value being returned. This function will not allocate memory. In addition, this function is only usable when retrieving numerical values - the PMIx_Value_unload(3) function should be used for all non-numerical values</p><h2>RETURN VALUE</h2>
<p>Returns <b>PMIX_SUCCESS</b> on success. On error, a negative value corresponding to a PMIx <b>errno</b> is returned.</p> <h2>EXAMPLES</h2>
<p>Unloading an int32_t:</p> 
<pre>pmix_value_t val;
int32_t i32;
pmix_status_t rc;
val.type = PMIX_INT32;
val.data.int32 = 1234;
rc = PMIx_Value_get_number(&amp;val, (void*)&amp;i32, PMIX_INT32);
</pre>
<p>On return of <b>PMIX_SUCCESS</b>, the variable <i>i32</i> will contain a value of <i>1234</i>. Similarly, the following use-case:</p> 
<pre>pmix_value_t val;
int16_t i16;
pmix_status_t rc;
val.type = PMIX_INT32;
val.data.int32 = 1234;
rc = PMIx_Value_get_number(&amp;val, (void*)&amp;i16, PMIX_INT16);
</pre>
<p>would also return <b>PMIX_SUCCESS</b>, with the variable <i>i16</i> containing a value of <i>1234</i> because that value lies within the range of an <b>int16_t</b>.</p>
<p>Similarly:</p> 
<pre>pmix_value_t val;
int32_t i32;
pmix_status_t rc;
val.type = PMIX_FLOAT;
val.data.fval = -1234.567;
rc = PMIx_Value_get_number(&amp;val, (void*)&amp;i32, PMIX_INT32);
</pre>
<p>would return <b>PMIX_SUCCESS</b>, with the variable <i>i32</i> containing a value of <i>-1234</i> which truncates the floating number, but:</p> 
<pre>pmix_value_t val;
uint32_t u32;
pmix_status_t rc;
val.type = PMIX_FLOAT;
val.data.fval = -1234.567;
rc = PMIx_Value_get_number(&amp;val, (void*)&amp;u32, PMIX_UINT32);
</pre>
<p>would return <b>PMIX_ERR_CHANGE_SIGN</b> as the sign requirements conflict.</p>
<p><b>See also:</b></p> <p>pmix_value_t(5)</p><h2>Copyright</h2>
<p>2014-2026, OpenPMIx Community</p>
