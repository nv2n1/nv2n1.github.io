---
title: "upscli_init(3)"
name: "upscli_init"
section: "3"
letter: "u"
url: "/docs/linux/man/3-upscli_init/"
description: "upscli_init – Initialize upsclient module specifying security properties."
---

<p>upscli_init – Initialize upsclient module specifying security properties.</p> <h2>SYNOPSIS</h2>
<pre><code>        #include &lt;upsclient.h&gt;
        int upscli_init(
                int certverify,
                const char *certpath,
                const char *certname,
                const char *certpasswd);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>upscli_init()</b> function initializes upsclient module and sets many TLS/SSL-related properties: <i>certverify</i> to 1 makes certificate verification required for all SSL connections and <i>certpath</i> is the location of certificate database.</p>

<p>•If compiled with OpenSSL, <i>certpath</i> refers to directory containing certificates where the certificates must be named according to their hash values ending in a &quot;.0&quot; extension. If two certificates result in the same hash value (thus file name), the &quot;.0&quot; can be incremented to &quot;.1&quot; and so on, as needed. The shell command for creating links in this manner would be:</p> <pre>:; ln -s ca.pem ./$(openssl x509 -hash -noout -in ca.pem).0</pre> <p>Alternatively, the c_rehash utility (provided by e.g. openssl-perl package) can take a directory and iterate it to link all certificates found in that directory, in the manner described above.</p> 
<p>•If compiled with NSS, <i>certpath</i> refers to a directory containing its database files.</p>
<p>If compiled with NSS and using SSL, you can specify <i>certname</i> with the name of the certificate to send to upsd, and <i>certpasswd</i> with the password used to decrypt certificate private key.</p>
<p>If compiled with NSS, it would normally log either the infamous message &quot;Init SSL without certificate database&quot; if no <i>certpath</i> was provided, or &quot;Init SSL with certificate database located at %s&quot; otherwise. Since some programmatic consumers become confused by such extra text on the stderr of tools they call (such as monitoring systems doing upsc queries), you can export an environment variable NUT_QUIET_INIT_SSL with string values &quot;true&quot;, &quot;TRUE&quot; or &quot;1&quot;, to avoid logging these messages and just emit them as debug stream (at verbosity 1 or higher).</p>
<p>As part of general initialization, <b>upscli_init()</b> function can call the <b>upscli_init_default_connect_timeout</b>(3) method (if it was never used before): this allows unmodified (legacy) NUT clients to consistently benefit from presence of the NUT_DEFAULT_CONNECT_TIMEOUT environment variable for <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3) attempts to be not blocking (as per default).</p>
<p>You can call <b><a href="/docs/linux/man/3-upscli_add_host_cert/">upscli_add_host_cert</a></b>(3) to register specific host security policy before initialize connections to them.</p>
<p>You must call <b><a href="/docs/linux/man/3-upscli_cleanup/">upscli_cleanup</a></b>(3) when exiting application.</p> <h2>RETURN VALUE</h2>
<p>The <b>upscli_init()</b> function returns <i>1</i> on success, or <i>-1</i> if an error occurs.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-upscli_add_host_cert/">upscli_add_host_cert</a></b>(3), <b><a href="/docs/linux/man/3-upscli_cleanup/">upscli_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-upscli_connect/">upscli_connect</a></b>(3), <b><a href="/docs/linux/man/3-upscli_disconnect/">upscli_disconnect</a></b>(3), <b>upscli_init_default_connect_timeout</b>(3), <b><a href="/docs/linux/man/3-upscli_fd/">upscli_fd</a></b>(3), <b><a href="/docs/linux/man/3-upscli_splitaddr/">upscli_splitaddr</a></b>(3), <b><a href="/docs/linux/man/3-upscli_splitname/">upscli_splitname</a></b>(3), <b><a href="/docs/linux/man/3-upscli_ssl/">upscli_ssl</a></b>(3), <b><a href="/docs/linux/man/3-upscli_strerror/">upscli_strerror</a></b>(3), <b><a href="/docs/linux/man/3-upscli_upserror/">upscli_upserror</a></b>(3)</p>
