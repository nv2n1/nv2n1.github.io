---
title: "SSL_COMP_free_compression_methods(3)"
name: "ssl_comp_free_compression_methods"
section: "3"
letter: "s"
url: "/docs/linux/man/3-ssl_comp_free_compression_methods/"
description: "SSL_COMP_add_compression_method, SSL_COMP_get_compression_methods, SSL_COMP_get0_name, SSL_COMP_get_id, SSL_COMP_free_compression_methods – handle SSL/TLS integrated compression methods"
---

<p>SSL_COMP_add_compression_method, SSL_COMP_get_compression_methods, SSL_COMP_get0_name, SSL_COMP_get_id, SSL_COMP_free_compression_methods – handle SSL/TLS integrated compression methods</p> <h2>SYNOPSIS</h2>
<pre><code> #include &lt;openssl/ssl.h&gt;
 int SSL_COMP_add_compression_method(int id, COMP_METHOD *cm);
 STACK_OF(SSL_COMP) *SSL_COMP_get_compression_methods(void);
 const char *SSL_COMP_get0_name(const SSL_COMP *comp);
 int SSL_COMP_get_id(const SSL_COMP *comp);</code></pre><p>The following function has been deprecated since OpenSSL 1.1.0, and can be hidden entirely by defining OPENSSL_API_COMPAT with a suitable version value, see openssl_user_macros(7):</p><pre><code> void SSL_COMP_free_compression_methods(void);</code></pre><h2>DESCRIPTION</h2>
<p><b>SSL_COMP_add_compression_method()</b> adds the compression method <b>cm</b> with the identifier <b>id</b> to the list of available compression methods. This list is globally maintained for all SSL operations within this application. It cannot be set for specific SSL_CTX or SSL objects.</p>
<p><b>SSL_COMP_get_compression_methods()</b> returns a stack of all of the available compression methods or NULL on error.</p>
<p><b>SSL_COMP_get0_name()</b> returns the name of the compression method <b>comp</b>.</p>
<p><b>SSL_COMP_get_id()</b> returns the id of the compression method <b>comp</b>.</p>
<p><b>SSL_COMP_free_compression_methods()</b> releases any resources acquired to maintain the internal table of compression methods.</p> <h2>NOTES</h2>
<p>The TLS standard (or SSLv3) allows the integration of compression methods into the communication. The TLS RFC does however not specify compression methods or their corresponding identifiers, so there is currently no compatible way to integrate compression with unknown peers. It is therefore currently not recommended to integrate compression into applications. Applications for non-public use may agree on certain compression methods. Using different compression methods with the same identifier will lead to connection failure.</p>
<p>An OpenSSL client speaking a protocol that allows compression (SSLv3, TLSv1) will unconditionally send the list of all compression methods enabled with <b>SSL_COMP_add_compression_method()</b> to the server during the handshake. Unlike the mechanisms to set a cipher list, there is no method available to restrict the list of compression method on a per connection basis.</p>
<p>An OpenSSL server will match the identifiers listed by a client against its own compression methods and will unconditionally activate compression when a matching identifier is found. There is no way to restrict the list of compression methods supported on a per connection basis.</p>
<p>If enabled during compilation, the OpenSSL library will have the following compression methods available:</p>
<dl> 
<dt><b>COMP_zlib()</b></dt> 
 
<dt><b>COMP_brotli()</b></dt> 
 
<dt><b>COMP_brotli_oneshot()</b></dt> 
 
<dt><b>COMP_zstd()</b></dt> 
 
<dt><b>COMP_zstd_oneshot()</b></dt> 

</dl> <h2>RETURN VALUES</h2>
<p><b>SSL_COMP_add_compression_method()</b> may return the following values:</p>
<dl> 
<dt>0</dt> 
<dd>The operation succeeded.</dd> 
<dt>1</dt> 
<dd>The operation failed. Check the error queue to find out the reason.</dd>
</dl>
<p><b>SSL_COMP_get_compression_methods()</b> returns the stack of compressions methods or NULL on error.</p>
<p><b>SSL_COMP_get0_name()</b> returns the name of the compression method or NULL on error.</p>
<p><b>SSL_COMP_get_id()</b> returns the name of the compression method or -1 on error.</p> <h2>SEE ALSO</h2>
<p><b>ssl</b>(7)</p> <h2>HISTORY</h2>
<p>The <b>SSL_COMP_free_compression_methods()</b> function was deprecated in OpenSSL 1.1.0. The <b>SSL_COMP_get0_name()</b> and <b>SSL_comp_get_id()</b> functions were added in OpenSSL 1.1.0d.</p> <h2>COPYRIGHT</h2>
<p>Copyright 2001-2020 The OpenSSL Project Authors. All Rights Reserved.</p>
<p>Licensed under the Apache License 2.0 (the &quot;License&quot;). You may not use this file except in compliance with the License. You can obtain a copy in the file LICENSE in the source distribution or at &lt;https://www.openssl.org/source/license.html&gt;.</p>
