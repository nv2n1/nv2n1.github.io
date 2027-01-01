---
title: "upscli_tryconnect(3)"
name: "upscli_tryconnect"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_tryconnect/"
description: "upscli_connect, upscli_tryconnect – Open a connection to a NUT upsd data server"
---

<p>upscli_connect, upscli_tryconnect – Open a connection to a NUT upsd data server</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        /* Open a connection to a NUT upsd data server (blocking by default) */
        int upscli_connect(UPSCONN_t *ups, const char *host, uint16_t port, int flags);
        /* Open a connection to a NUT upsd data server with specified timeout */
        int upscli_tryconnect(UPSCONN_t *ups, const char *host, uint16_t port, int flags,
                struct timeval * timeout);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_connect()</b> function takes the pointer <i>ups</i> to a UPSCONN_t state structure and opens a TCP connection to the <i>host</i> on the given <i>port</i>.</p>
<p>By default this makes a blocking connection attempt (until the system transport layer times out the underlying <b><a href="/docs/linux/man/2-select/">select</a></b>(2) call). A program-wide default timeout for this method can be configured with the <b>upscli_set_default_connect_timeout</b>(3) or <b>upscli_init_default_connect_timeout</b>(3) methods. For operations with explicit operation-specific timeout please use the <b>upscli_tryconnect()</b> method instead.</p>

<p><br/>
<b>Note</b></p><p>As part of general initialization, both the <b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3) function or the first call to <b>upscli_connect()</b> function, can call the <b>upscli_init_default_connect_timeout</b>(3) method (if it was never used before): this allows unmodified (legacy) NUT clients to consistently benefit from presence of the NUT_DEFAULT_CONNECT_TIMEOUT environment variable for <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3) attempts to be not blocking (as per default).</p>
 <p><i>flags</i> may be either UPSCLI_CONN_TRYSSL to try a SSL connection, or UPSCLI_CONN_REQSSL to require a SSL connection.</p>
<p>Introduced in version 2.7, an additional flag UPSCLI_CONN_CERTVERIF now exists to verify the signature offered during the SSL handshake. This flag should be used in conjunction with <b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3) and/or <b><a href="/docs/linux/man/3-upscli_add_host_cert/">upscli_add_host_cert</a></b>(3) calls before connecting in order to define a CA certificate with which to verify.</p>
<p>If SSL mode is required, this function will only return successfully if it is able to establish a SSL connection with the server. Possible reasons for failure include no SSL support on the server, and if <b>upsclient</b> itself hasn’t been compiled with SSL support.</p>
<p>You must call <b><a href="/docs/linux/man/3-upscli_disconnect/">upscli_disconnect</a></b>(3) when finished with a connection, or your program will slowly leak memory and file descriptors.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_connect()</b> function modifies the UPSCONN_t structure and returns <i>0</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_disconnect/">upscli_disconnect</a></b>(3), <b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3), <b><a href="/docs/linux/man/3-upscli_splitaddr/">upscli_splitaddr</a></b>(3), <b><a href="/docs/linux/man/3-upscli_splitname/">upscli_splitname</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b>upscli_get_default_connect_timeout</b>(3), <b>upscli_set_default_connect_timeout</b>(3), <b>upscli_init_default_connect_timeout</b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
