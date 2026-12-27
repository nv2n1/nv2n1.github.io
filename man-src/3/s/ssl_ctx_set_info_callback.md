---
title: "SSL_CTX_set_info_callback(3)"
name: "ssl_ctx_set_info_callback"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_info_callback/"
description: "SSL_CTX_set_info_callback, SSL_CTX_get_info_callback, SSL_set_info_callback, SSL_get_info_callback – handle information callback for SSL connections"
---

<p>SSL_CTX_set_info_callback, SSL_CTX_get_info_callback, SSL_set_info_callback, SSL_get_info_callback – handle information callback for SSL connections</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 void SSL_CTX_set_info_callback(SSL_CTX *ctx,
                                void (*callback) (const SSL *ssl, int type, int val));
 void (*SSL_CTX_get_info_callback(SSL_CTX *ctx)) (const SSL *ssl, int type, int val);
 void SSL_set_info_callback(SSL *ssl,
                            void (*callback) (const SSL *ssl, int type, int val));
 void (*SSL_get_info_callback(const SSL *ssl)) (const SSL *ssl, int type, int val);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_info_callback()</b> sets the <b>callback</b> function, that can be used to obtain state information for SSL objects created from <b>ctx</b> during connection setup and use. The setting for <b>ctx</b> is overridden from the setting for a specific SSL object, if specified. When <b>callback</b> is NULL, no callback function is used.</p>
<p><b>SSL_set_info_callback()</b> sets the <b>callback</b> function, that can be used to obtain state information for <b>ssl</b> during connection setup and use. When <b>callback</b> is NULL, the callback setting currently valid for <b>ctx</b> is used. <b>ssl</b> <b>MUST NOT</b> be NULL.</p>
<p><b>SSL_CTX_get_info_callback()</b> returns a pointer to the currently set information callback function for <b>ctx</b>.</p>
<p><b>SSL_get_info_callback()</b> returns a pointer to the currently set information callback function for <b>ssl</b>.</p> <h2>NOTES</h2>
<p>When setting up a connection and during use, it is possible to obtain state information from the SSL/TLS engine. When set, an information callback function is called whenever a significant event occurs such as: the state changes, an alert appears, or an error occurs.</p>
<p>The callback function is called as <b>callback(SSL *ssl, int where, int ret)</b>. The <b>where</b> argument specifies information about where (in which context) the callback function was called. If <b>ret</b> is 0, an error condition occurred. If an alert is handled, SSL_CB_ALERT is set and <b>ret</b> specifies the alert information.</p>
<p><b>where</b> is a bit-mask made up of the following bits:</p>
<dl> 
<dt>SSL_CB_LOOP</dt> 
<dd>Callback has been called to indicate state change or some other significant state machine event. This may mean that the callback gets invoked more than once per state in some situations.</dd> 
<dt>SSL_CB_EXIT</dt> 
<dd>Callback has been called to indicate exit of a handshake function. This will happen after the end of a handshake, but may happen at other times too such as on error or when IO might otherwise block and nonblocking is being used.</dd> 
<dt>SSL_CB_READ</dt> 
<dd>Callback has been called during read operation.</dd> 
<dt>SSL_CB_WRITE</dt> 
<dd>Callback has been called during write operation.</dd> 
<dt>SSL_CB_ALERT</dt> 
<dd>Callback has been called due to an alert being sent or received.</dd> 
<dt>SSL_CB_READ_ALERT (SSL_CB_ALERT|SSL_CB_READ)</dt> 
 
<dt>SSL_CB_WRITE_ALERT (SSL_CB_ALERT|SSL_CB_WRITE)</dt> 
 
<dt>SSL_CB_ACCEPT_LOOP (SSL_ST_ACCEPT|SSL_CB_LOOP)</dt> 
 
<dt>SSL_CB_ACCEPT_EXIT (SSL_ST_ACCEPT|SSL_CB_EXIT)</dt> 
 
<dt>SSL_CB_CONNECT_LOOP (SSL_ST_CONNECT|SSL_CB_LOOP)</dt> 
 
<dt>SSL_CB_CONNECT_EXIT (SSL_ST_CONNECT|SSL_CB_EXIT)</dt> 
 
<dt>SSL_CB_HANDSHAKE_START</dt> 
<dd>Callback has been called because a new handshake is started. It also occurs when resuming a handshake following a pause to handle early data.</dd> 
<dt>SSL_CB_HANDSHAKE_DONE</dt> 
<dd>Callback has been called because a handshake is finished. It also occurs if the handshake is paused to allow the exchange of early data.</dd>
</dl>
<p>The current state information can be obtained using the <b>SSL_state_string</b>(3) family of functions.</p>
<p>The <b>ret</b> information can be evaluated using the <b>SSL_alert_type_string</b>(3) family of functions.</p> <h2>RETURN VALUES</h2>
<p><b>SSL_set_info_callback()</b> does not provide diagnostic information.</p>
<p><b>SSL_get_info_callback()</b> returns the current setting.</p> <h2>EXAMPLES</h2>
<p>The following example callback function prints state strings, information about alerts being handled and error messages to the <b>bio_err</b> BIO.</p>

<pre> void apps_ssl_info_callback(const SSL *s, int where, int ret)
 {
     const char *str;
     int w = where &amp; ~SSL_ST_MASK;
     if (w &amp; SSL_ST_CONNECT)
         str = &quot;SSL_connect&quot;;
     else if (w &amp; SSL_ST_ACCEPT)
         str = &quot;SSL_accept&quot;;
     else
         str = &quot;undefined&quot;;
     if (where &amp; SSL_CB_LOOP) {
         BIO_printf(bio_err, &quot;%s:%s\n&quot;, str, SSL_state_string_long(s));
     } else if (where &amp; SSL_CB_ALERT) {
         str = (where &amp; SSL_CB_READ) ? &quot;read&quot; : &quot;write&quot;;
         BIO_printf(bio_err, &quot;SSL3 alert %s:%s:%s\n&quot;, str,
                    SSL_alert_type_string_long(ret),
                    SSL_alert_desc_string_long(ret));
     } else if (where &amp; SSL_CB_EXIT) {
         if (ret == 0) {
             BIO_printf(bio_err, &quot;%s:failed in %s\n&quot;,
                        str, SSL_state_string_long(s));
         } else if (ret &lt; 0) {
             BIO_printf(bio_err, &quot;%s:error in %s\n&quot;,
                        str, SSL_state_string_long(s));
         }
     }
 }
</pre> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7), <b>SSL_state_string</b>(3), <b>SSL_alert_type_string</b>(3)</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
