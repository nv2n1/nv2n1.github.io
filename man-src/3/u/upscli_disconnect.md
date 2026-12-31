---
title: "upscli_disconnect(3)"
name: "upscli_disconnect"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_disconnect/"
description: "upscli_disconnect – Disconnect from a UPS server"
---

<p>upscli_disconnect – Disconnect from a UPS server</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_disconnect(UPSCONN_t *ups);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_disconnect()</b> function takes the pointer <i>ups</i> to a UPSCONN_t state structure, shuts down the connection to the server, and frees dynamic memory used by the state structure.</p>
<p>The UPSCONN_t structure is no longer valid after this function is called.</p>
<p>This function must be called, or your program will leak memory and file descriptors.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_disconnect()</b> function returns <i>0</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
