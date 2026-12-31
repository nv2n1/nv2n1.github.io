---

title: "cmap_get(3)"
name: "cmap_get"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_get/"
description: "cmap_get – Retrieve value from CMAP"
---

<p>cmap_get – Retrieve value from CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_get (cmap_handle_t handle, const char *key_name, void *value, size_t *value_len, cmap_value_types_t *type);</code></pre><p>Also shortcuts for different types are defined</p><pre><code>cs_error_t cmap_get_int8 (cmap_handle_t handle, const char *key_name, int8_t *i8);
cs_error_t cmap_get_uint8 (cmap_handle_t handle, const char *key_name, uint8_t *u8);
cs_error_t cmap_get_int16 (cmap_handle_t handle, const char *key_name, int16_t *i16);
cs_error_t cmap_get_uint16 (cmap_handle_t handle, const char *key_name, uint16_t *u16);
cs_error_t cmap_get_int32 (cmap_handle_t handle, const char *key_name, int32_t *i32);
cs_error_t cmap_get_uint32 (cmap_handle_t handle, const char *key_name, uint32_t *u32);
cs_error_t cmap_get_int64 (cmap_handle_t handle, const char *key_name, int64_t *i64);
cs_error_t cmap_get_uint64 (cmap_handle_t handle, const char *key_name, uint64_t *u64);
cs_error_t cmap_get_float (cmap_handle_t handle, const char *key_name, float *flt);
cs_error_t cmap_get_double (cmap_handle_t handle, const char *key_name, double *dbl);
cs_error_t cmap_get_string (cmap_handle_t handle, const char *key_name, char **str);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_get</b> function is used to retrieve key from cmap previously set by <b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a>(3)</b> function. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>key_name</i> is name of key to get value from. <i>value</i> is pointer to preallocated data used as storage for data, but can be also NULL, and then only <i>value_len</i> and/or <i>type</i> is returned (both of them can also be NULL, allowing function to be used only for test of existence of key). If <i>value</i> is not NULL, actual length of value in map is checked against <i>*value_len.</i> If <i>*value_len</i> is shorter then length of value in map, error CS_ERR_INVALID_PARAM is returned. After successful copy of value, <i>*value_len</i> is set to actual length of value in map. Parameter <i>type</i> is pointer to memory, where type of value is stored after successful return. Pointer can also be NULL and then nothing is stored. Type can be one of:</p>
<p><b>CMAP_VALUETYPE_INT8</b> - 8-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT8</b> - 8-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_INT16</b> - 16-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT16</b> - 16-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_INT32</b> - 32-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT32</b> - 32-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_INT64</b> - 64-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT64</b> - 64-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_FLOAT</b> - Float value</p>
<p><b>CMAP_VALUETYPE_DOUBLE</b> - Double value</p>
<p><b>CMAP_VALUETYPE_STRING</b> - C-style string</p>
<p><b>CMAP_VALUETYPE_BINARY</b> - Binary data, byte with zero value has no special meaning</p>
<p>Shortcut functions tests cmap type with it's own type. If type didn't match, CS_ERR_INVALID_PARAM error is returned. No conversions are done, so for example <b>cmap_get_int16</b> is not able to return value with <b>CMAP_VALUETYPE_INT8</b> type.</p>
<p>String shortcut function returns newly allocated memory and caller is responsible for freeing that.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If value or key_name are unspecified, CS_ERR_INVALID_PARAM is returned. Same error is also returned if <i>value</i> is specified, and <i>*value_len</i> is too short for store of data. If key doesn't exists (it was not set by calling <b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a>(3)</b> function first) CS_ERR_NOT_EXIST error is returned. For helper functions, CS_ERR_INVALID_PARAM is returned if type stored in cmap doesn't match with type of helper function.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
