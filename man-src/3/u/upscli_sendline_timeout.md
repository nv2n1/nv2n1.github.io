---
title: "upscli_sendline_timeout(3)"
name: "upscli_sendline_timeout"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_sendline_timeout/"
description: "upscli_sendline, upscli_sendline_timeout – Send a single command to a UPS"
---

<p>upscli_sendline, upscli_sendline_timeout – Send a single command to a UPS</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        #include &lt;time.h&gt; /* or &lt;sys/time.h&gt; on some platforms */
        int upscli_sendline(UPSCONN_t *ups, const char *buf, size_t buflen);
        int upscli_sendline_timeout(UPSCONN_t *ups, const char *buf, size_t buflen,
                const time_t timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_sendline()</b> and <b>upscli_sendline_timeout()</b> functions take the pointer <i>ups</i> to a UPSCONN_t state structure and transmit a buffer <i>buf</i> of size <i>buflen</i> to the server.</p>
<p>The data in <i>buf</i> must be a fully formatted protocol command as no parsing of the buffer occurs within this function.</p>
<p>The difference between the two functions is that <b>upscli_sendline_timeout()</b> lets the caller decide the amount of time (<i>timeout</i> seconds) after which it should give up and return, whereas <b>upscli_sendline()</b> does not offer this freedom, and uses an immediate timeout (0 second).</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_sendline()</b> and <b>upscli_sendline_timeout()</b> functions return <i>0</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3), <b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
