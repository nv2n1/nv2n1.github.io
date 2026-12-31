---
title: "upscli_fd(3)"
name: "upscli_fd"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_fd/"
description: "upscli_fd – Get file descriptor for connection"
---

<p>upscli_fd – Get file descriptor for connection</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_fd(UPSCONN_t *ups);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_fd()</b> function takes the pointer <i>ups</i> to a UPSCONN_t state structure and returns the value of the file descriptor for that connection, if any.</p>
<p>This may be useful for determining if the connection to <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) has been lost.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_fd()</b> function returns the file descriptor, which may be any non-negative number.</p>
<p>It returns <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
