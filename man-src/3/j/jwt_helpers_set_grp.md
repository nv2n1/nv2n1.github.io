---
title: "jwt_helpers_set_grp(3)"
name: "jwt_helpers_set_grp"
section: "3"
letter: "j"
url: "/docs/linux/man/3-jwt_helpers_set_grp/"
description: "jwt_helpers_set_grp – Setters"
---

<p>jwt_helpers_set_grp – Setters</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define jwt_set_SET_INT(__v, __n, __x)
Setup a jwt_value_t to set an integer value. #define jwt_set_SET_STR(__v, __n, __x)
Setup a jwt_value_t to set a string value. #define jwt_set_SET_BOOL(__v, __n, __x)
Setup a jwt_value_t to set a boolean value. #define jwt_set_SET_JSON(__v, __n, __x)
Setup a jwt_value_t to set a JSON string.</code></pre><h2>Detailed Description</h2>
<p>When setting a value, you must set the type, name, and the specific val for the type. If the value already exists, then the function will return JWT_VALUE_ERR_EXISTS and value.error will be set the same. If value.replace is non-zero, then any existing value will be overwritten.</p>

<p><b>Remarks</b></p>
<p>When setting a JSON value, you can set value.name = NULL, in which case the entire header will be set to the JSON string pointed to by value.json_val. If value.replace is not set, only values that do not already exist will be set. If replace is set, then existing values will also be updated. There is no indication of which values are or aren't updated in either case.</p>
<p><b>Note</b></p>
<p>The replace flag must be set after calling jwt_set_SET_*() macro, as the macros will reset it back to 0.</p>

<pre>jwt_value_error_t ret;
jwt_value_t jval;
jwt_set_SET_STR(&amp;jval, &quot;iss&quot;, &quot;foo.example.com&quot;);
ret = jwt_builder_header_set(jwt, &amp;jval);
if (ret == JWT_VALUE_ERR_NONE)
    printf(&quot;iss updated to: %s\n&quot;, jval.str_val);</pre> <h2>Macro Definition Documentation</h2> <h3>#define jwt_set_SET_BOOL( __v, __n, __x)</h3>
<p><b>Value:</b></p>
<pre>    ({      \
    (__v)-&gt;type=JWT_VALUE_BOOL;(__v)-&gt;replace=0;    \
    (__v)-&gt;name=(__n);(__v)-&gt;bool_val=(__x);(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to set a boolean value.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value
<br/>
<i>__x</i> Value to set</p>
<p><b>Returns</b></p>
<p>No return value</p> <h3>#define jwt_set_SET_INT( __v, __n, __x)</h3>
<p><b>Value:</b></p>
<pre>    ({      \
    (__v)-&gt;type=JWT_VALUE_INT;(__v)-&gt;replace=0; \
    (__v)-&gt;name=(__n);(__v)-&gt;int_val=(__x);(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to set an integer value.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value
<br/>
<i>__x</i> Value to set</p>
<p><b>Returns</b></p>
<p>No return value</p> <h3>#define jwt_set_SET_JSON( __v, __n, __x)</h3>
<p><b>Value:</b></p>
<pre>    ({          \
    (__v)-&gt;type=JWT_VALUE_JSON;(__v)-&gt;replace=0;        \
    (__v)-&gt;name=(__n);(__v)-&gt;json_val=(__x);(__v)-&gt;error=0; \
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to set a JSON string.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value
<br/>
<i>__x</i> Value to set</p>
<p><b>Returns</b></p>
<p>No return value</p> <h3>#define jwt_set_SET_STR( __v, __n, __x)</h3>
<p><b>Value:</b></p>
<pre>    ({      \
    (__v)-&gt;type=JWT_VALUE_STR;(__v)-&gt;replace=0; \
    (__v)-&gt;name=(__n);(__v)-&gt;str_val=(__x);(__v)-&gt;error=0;\
    (__v);})</pre>

<p>Setup a <b>jwt_value_t</b> to set a string value.</p>
<p><b>Parameters</b></p>
<p><i>__v</i> Pointer to a <b>jwt_value_t</b> object
<br/>
<i>__n</i> Name of the value
<br/>
<i>__x</i> Value to set</p>
<p><b>Returns</b></p>
<p>No return value</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for LibJWT from the source code.</p>
