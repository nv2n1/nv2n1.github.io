---
title: "jwt_helpers_get_grp(3)"
name: "jwt_helpers_get_grp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_helpers_get_grp/"
description: "jwt_helpers_get_grp – Getters"
---

<p>jwt_helpers_get_grp – Getters</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define jwt_set_GET_INT(__v, __n)
Setup a jwt_value_t to get an integer value. #define jwt_set_GET_STR(__v, __n)
Setup a jwt_value_t to get a string value. #define jwt_set_GET_BOOL(__v, __n)
Setup a jwt_value_t to get a boolean value. #define jwt_set_GET_JSON(__v, __n)
Setup a jwt_value_t to get a JSON string.</code></pre><h2>Detailed Description</h2>
<p>When getting a value, you must set type and name. On a successful return, the the value specific to the type will be filled in. Common error responses for this function are JWT_VALUE_ERR_NOEXIST when the name does not exist, and JWT_VALUE_ERR_TYPE, when the named object is not of the type you requested (e.g. you requested a string, but it's an integer value).</p>

<p><b>Remarks</b></p>
<p>When getting a JSON value, you can set value.name = NULL, in which case the entire header is returned. Also, the resulting value.json_val will be using allocated memory and must be freed by the caller.</p>
<p><b>Note</b></p>
<p>Normally JSON is retrieved in compact form. If you set <b>jwt_value_t.pretty</b>, then you will get a tabbed format suitable for human viewing. This must be set after calling <b>jwt_set_GET_JSON()</b>.</p>

<pre>jwt_value_error_t ret;
jwt_value_t jval;
jwt_set_GET_INT(&amp;jval, &quot;h1&quot;);
ret = jwt_builder_claim_get(builder, &amp;jval);
if (ret == JWT_VALUE_ERR_NONE)
    printf(&quot;h1 = %d\n&quot;, jval.int_val);</pre> <h2>Macro Definition Documentation</h2> <h3>#define jwt_set_GET_BOOL( __v, __n)</h3>
<p><b>Value:</b></p>
<pre>    ({  \
    (__v)-&gt;type=JWT_VALUE_BOOL; \
    (__v)-&gt;name=(__n);(__v)-&gt;bool_val=0;(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to get a boolean value.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value</p>
<p><b>Returns</b></p>
<p>No return value</p> <h3>#define jwt_set_GET_INT( __v, __n)</h3>
<p><b>Value:</b></p>
<pre>    ({  \
    (__v)-&gt;type=JWT_VALUE_INT;  \
    (__v)-&gt;name=(__n);(__v)-&gt;int_val=0;(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to get an integer value.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value</p>
<p><b>Returns</b></p>
<p>No return value</p> <h3>#define jwt_set_GET_JSON( __v, __n)</h3>
<p><b>Value:</b></p>
<pre>    ({          \
    (__v)-&gt;type=JWT_VALUE_JSON;(__v)-&gt;pretty=0; \
    (__v)-&gt;name=(__n);(__v)-&gt;json_val=NULL;(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to get a JSON string.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value</p>
<p><b>Returns</b></p>
<p>No return value</p> <h3>#define jwt_set_GET_STR( __v, __n)</h3>
<p><b>Value:</b></p>
<pre>    ({  \
    (__v)-&gt;type=JWT_VALUE_STR;  \
    (__v)-&gt;name=(__n);(__v)-&gt;str_val=NULL;(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to get a string value.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value</p>
<p><b>Returns</b></p>
<p>No return value</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
