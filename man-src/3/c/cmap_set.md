---

title: "cmap_set(3)"
name: "cmap_set"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_set/"
description: "cmap_set – Store value in CMAP"
---

<p>cmap_set – Store value in CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_set (cmap_handle_t handle, const char *key_name, const void *value, size_t value_len, cmap_value_types_t type);</code></pre><p>Also shortcuts for different types are defined</p><pre><code>cs_error_t cmap_set_int8(cmap_handle_t handle, const char *key_name, int8_t value);
cs_error_t cmap_set_uint8(cmap_handle_t handle, const char *key_name, uint8_t value);
cs_error_t cmap_set_int16(cmap_handle_t handle, const char *key_name, int16_t value);
cs_error_t cmap_set_uint16(cmap_handle_t handle, const char *key_name, uint16_t value);
cs_error_t cmap_set_int32(cmap_handle_t handle, const char *key_name, int32_t value);
cs_error_t cmap_set_uint32(cmap_handle_t handle, const char *key_name, uint32_t value);
cs_error_t cmap_set_int64(cmap_handle_t handle, const char *key_name, int64_t value);
cs_error_t cmap_set_uint64(cmap_handle_t handle, const char *key_name, uint64_t value);
cs_error_t cmap_set_float(cmap_handle_t handle, const char *key_name, float value);
cs_error_t cmap_set_double(cmap_handle_t handle, const char *key_name, double value);
cs_error_t cmap_set_string(cmap_handle_t handle, const char *key_name, const char *value);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_set</b> function is used to store key inside cmap. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>key_name</i> is name of key to set value. Key name is limited by minimal (CMAP_KEYNAME_MINLEN, currently 3) and maximal (CMAP_KEYNAME_MAXLEN, currently 255) length. Also key can contain only limited set of characters expressed by regexp [a-zA-Z0-9._-/:]*. <i>value</i> is pointer to allocated data which will be stored inside CMAP. Length of value (number of bytes) is supplied as <i>value_len</i> parameter. Last parameter is <i>type</i> which gives type of value. It may be one of:</p>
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

 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If value or key_name are unspecified, CS_ERR_INVALID_PARAM is returned. Too short or too long key_name returns CS_ERR_NAME_TOO_LONG error code. Some of keys may be tagged read-only directly in corosync and setting such key will result in CS_ERR_ACCESS error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_get/">cmap_get</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
