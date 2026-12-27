---
title: "BIO_hostserv_priorities(3)"
name: "bio_hostserv_priorities"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bio_hostserv_priorities/"
description: "BIO_hostserv_priorities, BIO_parse_hostserv – utility routines to parse a standard host and service string"
---

<p>BIO_hostserv_priorities, BIO_parse_hostserv – utility routines to parse a standard host and service string</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/bio.h&gt;
 enum BIO_hostserv_priorities {
     BIO_PARSE_PRIO_HOST, BIO_PARSE_PRIO_SERV
 };
 int BIO_parse_hostserv(const char *hostserv, char **host, char **service,
                        enum BIO_hostserv_priorities hostserv_prio);</code></pre><h2>DESCRIPTION</h2>
<p><b>BIO_parse_hostserv()</b> will parse the information given in <b>hostserv</b>, create strings with the hostname and service name and give those back via <b>host</b> and <b>service</b>. Those will need to be freed after they are used. <b>hostserv_prio</b> helps determine if <b>hostserv</b> shall be interpreted primarily as a hostname or a service name in ambiguous cases.</p>
<p>The syntax the <b>BIO_parse_hostserv()</b> recognises is:</p>

<pre> host + ':' + service
 host + ':' + '*'
 host + ':'
        ':' + service
 '*'  + ':' + service
 host
 service
</pre>
<p>The host part can be a name or an IP address. If it's a IPv6 address, it MUST be enclosed in brackets, such as '[::1]'.</p>
<p>The service part can be a service name or its port number. A service name will be mapped to a port number using the system function <b>getservbyname()</b>.</p>
<p>The returned values will depend on the given <b>hostserv</b> string and <b>hostserv_prio</b>, as follows:</p>

<pre> host + ':' + service  =&gt; *host = &quot;host&quot;, *service = &quot;service&quot;
 host + ':' + '*'      =&gt; *host = &quot;host&quot;, *service = NULL
 host + ':'            =&gt; *host = &quot;host&quot;, *service = NULL
        ':' + service  =&gt; *host = NULL, *service = &quot;service&quot;
  '*' + ':' + service  =&gt; *host = NULL, *service = &quot;service&quot;
 in case no ':' is present in the string, the result depends on
 hostserv_prio, as follows:
 when hostserv_prio == BIO_PARSE_PRIO_HOST
 host                 =&gt; *host = &quot;host&quot;, *service untouched
 when hostserv_prio == BIO_PARSE_PRIO_SERV
 service              =&gt; *host untouched, *service = &quot;service&quot;
</pre> <h2>RETURN VALUES</h2>
<p><b>BIO_parse_hostserv()</b> returns 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>BIO_ADDRINFO</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2016-2021 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
