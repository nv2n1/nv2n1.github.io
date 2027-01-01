---
title: "upscli_set_default_connect_timeout(3)"
name: "upscli_set_default_connect_timeout"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_set_default_connect_timeout/"
description: "upscli_set_default_connect_timeout – Configure upsclient module aspect of default timeout for initial connections."
---

<p>upscli_set_default_connect_timeout – Configure upsclient module aspect of default timeout for initial connections.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_set_default_connect_timeout(const char *secs);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_set_default_connect_timeout()</b> function assigns upsclient module internal default connection timeout for <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3) from a C string which represents a floating-point non-negative number (invalid parsing is ignored and does not modify the previously stored value), a NULL argument value sets the internal timeout to <i>0</i> meaning indefinitely blocking (NUT default for this method over at least 20 years).</p>
<p>While this method can be called explicitly, it is recommended to call the <b>upscli_init_default_connect_timeout</b>(3) for consistent setting from a number of sources with different priority.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_set_default_connect_timeout()</b> function returns <i>0</i> on success (either if the strings was NULL so the built-in default <i>0</i> is applied, or if its content was valid and its value got applied), or <i>-1</i> if an error occurs (string was not NULL, and its content was not valid — not a number, negative, etc.)</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b>upscli_tryconnect</b>(3), <b>upscli_init_default_connect_timeout</b>(3), <b>upscli_get_default_connect_timeout</b>(3)</p>
