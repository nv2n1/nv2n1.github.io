---
title: "upscli_ssl(3)"
name: "upscli_ssl"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_ssl/"
description: "upscli_ssl – Check SSL mode for current connection"
---

<p>upscli_ssl – Check SSL mode for current connection</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_ssl(UPSCONN_t *ups);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_ssl</b>() function takes the pointer <i>ups</i> to a UPSCONN_t state structure. It only returns <i>1</i> if SSL support has been compiled into the <b><a href="/docs/linux/man/3-upsclient/">upsclient</a></b>(3) library, and if it was successfully enabled for this connection.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_ssl</b>() function returns <i>1</i> if SSL is running, and <i>0</i> if not. It returns <i>-1</i> in the event of an error.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3), <b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
