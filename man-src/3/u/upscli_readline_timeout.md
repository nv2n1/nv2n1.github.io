---
title: "upscli_readline_timeout(3)"
name: "upscli_readline_timeout"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_readline_timeout/"
description: "upscli_readline, upscli_readline_timeout – Read a single response from a UPS"
---

<p>upscli_readline, upscli_readline_timeout – Read a single response from a UPS</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        #include &lt;time.h&gt; /* or &lt;sys/time.h&gt; on some platforms */
        int upscli_readline(UPSCONN_t *ups, char *buf, size_t buflen);
        int upscli_readline_timeout(UPSCONN_t *ups, char *buf, size_t buflen,
                const time_t timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_readline()</b> and <b>upscli_readline_timeout()</b> functions take the pointer <i>ups</i> to a UPSCONN_t state structure, receive a single line from the server, and copy up to <i>buflen</i> bytes of the response into the buffer <i>buf</i>.</p>
<p>Some parsing of the string occurs during reception. In particular, ERR messages from <b><a href="/docs/linux/man/8-upsd/">upsd</a></b>(8) are detected and will cause this function to return <i>-1</i>.</p>
<p>The difference between the two functions is that <b>upscli_readline_timeout()</b> lets the caller decide the amount of time (<i>timeout</i> seconds) after which it should give up and return, whereas <b>upscli_readline()</b> does not offer this freedom, and uses NUT default network timeout (5 seconds).</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_readline()</b> and <b>upscli_readline_timeout()</b> functions return <i>0</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_get/">upscli_get</a></b>(3), <b><a href="/docs/linux/man/3-upscli_readline/">upscli_readline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_sendline/">upscli_sendline</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
