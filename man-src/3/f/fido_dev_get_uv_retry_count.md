---
title: "fido_dev_get_uv_retry_count(3)"
name: "fido_dev_get_uv_retry_count"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_get_uv_retry_count/"
description: "fido_dev_set_pin, fido_dev_get_retry_count, fido_dev_get_uv_retry_count, fido_dev_reset – FIDO2 device management functions"
---

<p><code>fido_dev_set_pin</code>, <code>fido_dev_get_retry_count</code>, <code>fido_dev_get_uv_retry_count</code>, <code>fido_dev_reset</code> – FIDO2 device management functions</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_set_pin(fido_dev_t *dev, const char *pin, const char *oldpin);
int
fido_dev_get_retry_count(fido_dev_t *dev, int *retries);
int
fido_dev_get_uv_retry_count(fido_dev_t *dev, int *retries);
int
fido_dev_reset(fido_dev_t *dev);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>fido_dev_set_pin</code>() function sets the PIN of device <var>dev</var> to <var>pin</var>, where <var>pin</var> is a NUL-terminated UTF-8 string. If <var>oldpin</var> is not NULL, the device's PIN is changed from <var>oldpin</var> to <var>pin</var>, where <var>pin</var> and <var>oldpin</var> are NUL-terminated UTF-8 strings.</p>
<p>The <code>fido_dev_get_retry_count</code>() function fills <var>retries</var> with the number of PIN retries left in <var>dev</var> before lock-out, where <var>retries</var> is an addressable pointer.</p>
<p>The <code>fido_dev_get_uv_retry_count</code>() function fills <var>retries</var> with the number of built-in UV retries left in <var>dev</var> before built-in UV is disabled, where <var>retries</var> is an addressable pointer.</p>
<p>The <code>fido_dev_reset</code>() function performs a reset on <var>dev</var>, resetting the device's PIN and erasing credentials stored on the device.</p>
<p>Please note that <code>fido_dev_set_pin</code>(), <code>fido_dev_get_retry_count</code>(), <code>fido_dev_get_uv_retry_count</code>(), and <code>fido_dev_reset</code>() are synchronous and will block if necessary.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_dev_set_pin</code>(), <code>fido_dev_get_retry_count</code>(), <code>fido_dev_get_uv_retry_count</code>(), and <code>fido_dev_reset</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>SEE ALSO</h2>
<p>fido_cbor_info_uv_attempts(3)</p> <h2>CAVEATS</h2>
<p>Regarding <code>fido_dev_reset</code>(), the actual user-flow to perform a reset is outside the scope of the FIDO2 specification, and may therefore vary depending on the authenticator. Yubico authenticators will return <code>FIDO_ERR_NOT_ALLOWED</code> if a reset is issued later than 5 seconds after power-up, and <code>FIDO_ERR_ACTION_TIMEOUT</code> if the user fails to confirm the reset by touching the key within 30 seconds.</p>
