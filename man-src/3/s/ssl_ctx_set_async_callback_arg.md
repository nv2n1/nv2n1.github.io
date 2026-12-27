---
title: "SSL_CTX_set_async_callback_arg(3)"
name: "ssl_ctx_set_async_callback_arg"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_ctx_set_async_callback_arg/"
description: "SSL_CTX_set_async_callback, SSL_CTX_set_async_callback_arg, SSL_set_async_callback, SSL_set_async_callback_arg, SSL_get_async_status, SSL_async_callback_fn – manage asynchronous operations"
---

<p>SSL_CTX_set_async_callback, SSL_CTX_set_async_callback_arg, SSL_set_async_callback, SSL_set_async_callback_arg, SSL_get_async_status, SSL_async_callback_fn – manage asynchronous operations</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 typedef int (*SSL_async_callback_fn)(SSL *s, void *arg);
 int SSL_CTX_set_async_callback(SSL_CTX *ctx, SSL_async_callback_fn callback);
 int SSL_CTX_set_async_callback_arg(SSL_CTX *ctx, void *arg);
 int SSL_set_async_callback(SSL *s, SSL_async_callback_fn callback);
 int SSL_set_async_callback_arg(SSL *s, void *arg);
 int SSL_get_async_status(SSL *s, int *status);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_CTX_set_async_callback()</b> sets an asynchronous callback function. All <b>SSL</b> objects generated based on this <b>SSL_CTX</b> will get this callback. If a provider supports the callback mechanism, it will be automatically called if <b>SSL_MODE_ASYNC</b> has been set and the provider completes a cryptography operation to notify the application to resume the paused work flow.</p>
<p><b>SSL_CTX_set_async_callback_arg()</b> sets the callback argument.</p>
<p><b>SSL_set_async_callback()</b> allows an application to set a callback in an asynchronous <b>SSL</b> object, so that when an provider completes a cryptography operation, the callback will be called to notify the application to resume the paused work flow.</p>
<p><b>SSL_set_async_callback_arg()</b> sets an argument for the <b>SSL</b> object when the above callback is called.</p>
<p><b>SSL_get_async_status()</b> returns the provider status. This function facilitates the communication from the provider to the application. During an SSL session, cryptographic operations are dispatched to a provider. The provider status is very useful for an application to know if the operation has been successfully dispatched. If the provider does not support this additional callback method, <b>ASYNC_STATUS_UNSUPPORTED</b> will be returned. See <b>ASYNC_WAIT_CTX_set_status()</b> for a description of all of the status values.</p>
<p>An example of the above functions would be the following:</p>
<dl> 
<dt>1.</dt> 
<dd>Application sets the async callback and callback data on an SSL connection by calling <b>SSL_set_async_callback()</b>.</dd> 
<dt>2.</dt> 
<dd>Application sets <b>SSL_MODE_ASYNC</b> and makes an asynchronous SSL call.</dd> 
<dt>3.</dt> 
<dd>OpenSSL submits the asynchronous request to the provider. If a retry occurs at this point then the status within the <b>ASYNC_WAIT_CTX</b> would be set and the async callback function would be called (goto Step 7).</dd> 
<dt>4.</dt> 
<dd>The OpenSSL provider pauses the current job and returns, so that the application can continue processing other connections.</dd> 
<dt>5.</dt> 
<dd>At a future point in time (probably via a polling mechanism or via an interrupt) the provider will become aware that the asynchronous request has finished processing.</dd> 
<dt>6.</dt> 
<dd>The provider will call the application's callback passing the callback data as a parameter.</dd> 
<dt>7.</dt> 
<dd>The callback function should then run. Note: it is a requirement that the callback function is small and nonblocking as it will be run in the context of a polling mechanism or an interrupt.</dd> 
<dt>8.</dt> 
<dd>It is the application's responsibility via the callback function to schedule recalling the OpenSSL asynchronous function and to continue processing.</dd> 
<dt>9.</dt> 
<dd>The callback function has the option to check the status returned via <b>SSL_get_async_status()</b> to determine whether a retry happened instead of the request being submitted, allowing different processing if required.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>SSL_CTX_set_async_callback()</b>, <b>SSL_set_async_callback()</b>, <b>SSL_CTX_set_async_callback_arg()</b>, <b>SSL_CTX_set_async_callback_arg()</b> and <b>SSL_get_async_status()</b> return 1 on success or 0 on error.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p><b>SSL_CTX_set_async_callback()</b>, <b>SSL_CTX_set_async_callback_arg()</b>, <b>SSL_set_async_callback()</b>, <b>SSL_set_async_callback_arg()</b> and <b>SSL_get_async_status()</b> were first added to OpenSSL 3.0.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2019-2025 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
