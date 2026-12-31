---
title: "upscli_strerror(3)"
name: "upscli_strerror"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_strerror/"
description: "upscli_strerror – Return a string describing error condition"
---

<p>upscli_strerror – Return a string describing error condition</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        const char *upscli_strerror(UPSCONN_t *ups);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_strerror</b>() function takes the pointer <i>ups</i> to a UPSCONN_t state structure and returns a string describing the last error which occurred on this connection. The string is valid until the next call to <b>upscli_strerror</b>().</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_strerror</b>() function returns a description of the error, or an &quot;unknown error&quot; message if the error code is not recognized.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3), <b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
