---

title: "cmap_dec(3)"
name: "cmap_dec"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cmap_dec/"
description: "cmap_inc – Decrease already stored value in CMAP"
---

<p>cmap_inc – Decrease already stored value in CMAP</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;corosync/cmap.h&gt;
cs_error_t cmap_dec (cmap_handle_t handle, const char *key_name);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>cmap_dec</b> function is used to decrease integer value of already stored key inside cmap. The <i>handle</i> argument is connection to CMAP database obtained by calling <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a>(3)</b> function. <i>key_name</i> is name of key to increase value of.</p>
<p>Function is defined only on values where increase makes sense and is well defined, so it can be one of:</p>
<p><b>CMAP_VALUETYPE_INT8</b> - 8-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT8</b> - 8-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_INT16</b> - 16-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT16</b> - 16-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_INT32</b> - 32-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT32</b> - 32-bit unsigned integer</p>
<p><b>CMAP_VALUETYPE_INT64</b> - 64-bit signed integer</p>
<p><b>CMAP_VALUETYPE_UINT64</b> - 64-bit unsigned integer</p>
<p>Overflow/underflow is not detected and it's ignored.</p>
 <h2>RETURN VALUE</h2>
<p>This call returns the CS_OK value if successful. If value or key_name are unspecified, CS_ERR_INVALID_PARAM is returned. CS_ERR_NOT_EXIST error is returned if key doesn't exist (wasn't created by calling <b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a>(3)</b> first). Some of keys may be tagged read-only directly in corosync and setting such key will result in CS_ERR_ACCESS error.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cmap_get/">cmap_get</a></b>(3), <b><a href="/docs/linux/man/3-cmap_set/">cmap_set</a></b>(3), <b><a href="/docs/linux/man/3-cmap_initialize/">cmap_initialize</a></b>(3), <b>cmap_overview</b>(3)</p>
<p><b>CS_ERR_TRY_AGAIN</b> Resource temporarily unavailable</p>
<p><b>CS_ERR_INVALID_PARAM</b> Invalid argument</p>
<p><b>CS_ERR_ACCESS</b> Permission denied</p>
<p><b>CS_ERR_LIBRARY</b> The connection failed</p>
<p><b>CS_ERR_INTERRUPT</b> System call interrupted by a signal</p>
<p><b>CS_ERR_NOT_SUPPORTED</b> The requested protocol/functionality not supported</p>
<p><b>CS_ERR_MESSAGE_ERROR</b> Incorrect auth message received</p>
<p><b>CS_ERR_NO_MEMORY</b> Not enough memory to complete the requested task</p>
