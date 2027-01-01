---
title: "upscli_get_default_connect_timeout(3)"
name: "upscli_get_default_connect_timeout"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_get_default_connect_timeout/"
description: "upscli_get_default_connect_timeout – Return the upsclient module default timeout for initial connections."
---

<p>upscli_get_default_connect_timeout – Return the upsclient module default timeout for initial connections.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_get_default_connect_timeout(struct timeval *ptv);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_get_default_connect_timeout()</b> function takes the pointer <i>ptv</i> to a <i>struct timeval</i> and returns the default network timeout for initial connections last assigned with <b>upscli_set_default_connect_timeout</b>(3).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b>upscli_tryconnect</b>(3), <b>upscli_init_default_connect_timeout</b>(3), <b>upscli_set_default_connect_timeout</b>(3)</p>
