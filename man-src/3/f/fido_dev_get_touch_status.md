---
title: "fido_dev_get_touch_status(3)"
name: "fido_dev_get_touch_status"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fido_dev_get_touch_status/"
description: "fido_dev_get_touch_begin, fido_dev_get_touch_status – asynchronously wait for touch on a FIDO2 authenticator"
---

<p><code>fido_dev_get_touch_begin</code>, <code>fido_dev_get_touch_status</code> – asynchronously wait for touch on a FIDO2 authenticator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;fido.h&gt;
int
fido_dev_get_touch_begin(fido_dev_t *dev);
int
fido_dev_get_touch_status(fido_dev_t *dev, int *touched, int ms);</code></pre><h2>DESCRIPTION</h2>
<p>The functions described in this page allow an application to asynchronously wait for touch on a FIDO2 authenticator. This is useful when multiple authenticators are present and the application needs to know which one to use.</p>
<p>The <code>fido_dev_get_touch_begin</code>() function initiates a touch request on <var>dev</var>.</p>
<p>The <code>fido_dev_get_touch_status</code>() function continues an ongoing touch request on <var>dev</var>, blocking up to <var>ms</var> milliseconds. On success, <var>touched</var> will be updated to reflect the touch request status. If <var>touched</var> is 1, the device was touched, and the touch request is terminated. If <var>touched</var> is 0, the application may call <code>fido_dev_get_touch_status</code>() to continue the touch request, or <code>fido_dev_cancel</code>() to terminate it.</p> <h2>RETURN VALUES</h2>
<p>The error codes returned by <code>fido_dev_get_touch_begin</code>() and <code>fido_dev_get_touch_status</code>() are defined in <code>&lt;fido/err.h&gt;</code>. On success, <code>FIDO_OK</code> is returned.</p> <h2>EXAMPLES</h2>
<p>Please refer to <i>examples/select.c</i> in <i>libfido2's</i> source tree.</p> <h2>SEE ALSO</h2>
<p>fido_dev_cancel(3)</p> <h2>CAVEATS</h2>
<p>The <code>fido_dev_get_touch_status</code>() function will cause a command to be transmitted to U2F authenticators. These transmissions should not exceed a frequency of 5Hz.</p>
