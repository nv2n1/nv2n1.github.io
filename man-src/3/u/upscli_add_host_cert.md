---
title: "upscli_add_host_cert(3)"
name: "upscli_add_host_cert"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_add_host_cert/"
description: "upscli_add_host_cert – Register a security rule for an host."
---

<p>upscli_add_host_cert – Register a security rule for an host.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        void upscli_add_host_cert(
                const char* hostname,
                const char* certname,
                int certverify,
                int forcessl);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_add_host_cert()</b> function registers a security rule associated to the <i>hostname</i>. All connections to this host use this rule.</p>
<p>The rule is composed of the certificate name <i>certname</i> expected for the host, <i>certverify</i> if the certificate must be validated for the host and <i>forcessl</i> if a secured connection must be used to connect to the host.</p>
<p>Note: This call only functions if upsclient has been compiled with NSS support. If instead it was compiled with OpenSSL support, this function contains an empty definition and will take no action when called.</p> <h2>RETURN VALUE</h2>
<p><b>upscli_add_host_cert()</b> returns no value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_init/">upscli_init</a></b>(3), <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
