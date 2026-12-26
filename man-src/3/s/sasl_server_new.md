---
title: "sasl_server_new(3)"
name: "sasl_server_new"
section: "3"
letter: "s"
url: "/docs/linux/man/3-sasl_server_new/"
description: "sasl_server_new – Cyrus SASL documentation"
---

<p>sasl_server_new – Cyrus SASL documentation</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sasl/sasl.h&gt;
int sasl_server_new(const char *service,
                const char *serverFQDN,
                const char *user_realm,
                const char *iplocalport,
                const char *ipremoteport,
                const sasl_callback_t *callbacks,
                unsigned flags,
                sasl_conn_t ** pconn);</code></pre><h2>DESCRIPTION</h2> <dl> 
<dt><b>int sasl_server_new(const char *service,</b></dt> 
 
<dt><b>const char *serverFQDN,</b></dt> 
 
<dt><b>const char *user_realm,</b></dt> 
 
<dt><b>const char *iplocalport,</b></dt> 
 
<dt><b>const char *ipremoteport,</b></dt> 
 
<dt><b>const sasl_callback_t *callbacks,</b></dt> 
 
<dt><b>unsigned flags,</b></dt> 
 
<dt><b>sasl_conn_t ** pconn);</b></dt> 
<dd><b>sasl_server_new()</b> creates a new SASL context. This context will be used for all SASL calls for one connection. It handles both authentication and integrity/encryption layers after authentication.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>service</b> – is the registered name of the service (usually the protocol name) using SASL (e.g. “imap”).</li> <li><b>serverFQDN</b> – is the fully qualified server domain name. NULL means use gethostname(). This is useful for multi-homed servers.</li> <li><b>user_realm</b> – is the domain of the user agent. This is usually not necessary (NULL is default)</li> <li><b>iplocalport</b> – <p>is the IP and port of the local side of the connection, or NULL. If iplocalport is NULL it will disable mechanisms that require IP address information. This strings must be in one of the following formats:</p> </li>
</ul> <ul> <li>”a.b.c.d;port” (IPv4),</li> <li>”e:f:g:h:i:j:k:l;port” (IPv6), or</li> <li>”e:f:g:h:i:j:a.b.c.d;port” (IPv6)</li>
</ul>

<ul> <li><b>ipremoteport</b> – is the IP and port of the remote side of the connection, or NULL (see iplocalport)</li> <li><b>flags</b> – are connection flags (see below)</li> <li><b>pconn</b> – is a pointer to the connection context allocated by the library. This structure will be used for all future SASL calls for this connection.</li>
</ul>
<h3>Connection flags</h3>
<p>Flags that may be passed to <b>sasl_server_new()</b>:</p> <ul> <li><i>SASL_SUCCESS_DATA</i>: The protocol supports a server‐last send</li> <li></li>
</ul> <dl> 
<dt><b><i>SASL_NEED_PROXY</i>: Force the use of a mechanism that supports an</b></dt> 
<dd>authorization id that is not the authentication id.</dd>
</dl>
<h2>RETURN VALUE</h2>
<p>SASL callback functions should return SASL return codes. See sasl.h for a complete list. <b>SASL_OK</b> &lt;#c.SASL_OK&gt; indicates success.</p>
<p>Other return codes indicate errors and should either be handled or the authentication session should be quit.</p> <h2>SEE ALSO</h2>
<p><b>RFC 4422</b> &lt;https://datatracker.ietf.org/doc/html/rfc4422.html&gt;,:saslman:<i><a href="/docs/linux/man/3-sasl/">sasl</a>(3)</i>, <a href="/docs/linux/man/3-sasl_server_init/">sasl_server_init</a>(3) &lt;#std-saslman-sasl_server_init-3&gt;, <a href="/docs/linux/man/3-sasl_server_start/">sasl_server_start</a>(3) &lt;#std-saslman-sasl_server_start-3&gt;, <a href="/docs/linux/man/3-sasl_server_step/">sasl_server_step</a>(3) &lt;#std-saslman-sasl_server_step-3&gt;, <a href="/docs/linux/man/3-sasl_setprop/">sasl_setprop</a>(3) &lt;#std-saslman-sasl_setprop-3&gt;, <a href="/docs/linux/man/3-sasl_errors/">sasl_errors</a>(3) &lt;#std-saslman-sasl_errors-3&gt;</p> <h2>Author</h2>
<p>The Cyrus Team</p> <h2>Copyright</h2>
<p>1993-2016, The Cyrus Team</p>
