---
title: "curlopt_ssl_options(3)"
name: "curlopt_ssl_options"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ssl_options/"
description: "curlopt_ssl_options – SSL behavior options"
---

<p>CURLOPT_SSL_OPTIONS – SSL behavior options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSL_OPTIONS, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long with a bitmask to tell libcurl about specific SSL behaviors. Available bits:</p>
<dl> 
<dt>CURLSSLOPT_ALLOW_BEAST</dt> 
<dd>Tells libcurl to not attempt to use any workarounds for a security flaw in the SSL3 and TLS1.0 protocols. If this option is not used or this bit is set to 0, the SSL layer libcurl uses may use a work-around for this flaw although it might cause interoperability problems with some (older) SSL implementations. <p><b>WARNING:</b> avoiding this work-around lessens the security, and by setting this option to 1 you ask for exactly that. This option is only supported for Secure Transport and OpenSSL.</p> </dd> 
<dt>CURLSSLOPT_NO_REVOKE</dt> 
<dd>Tells libcurl to disable certificate revocation checks for those SSL backends where such behavior is present. This option is only supported for Schannel (the native Windows SSL library), with an exception in the case of Windows' Untrusted Publishers block list which it seems cannot be bypassed.</dd> 
<dt>CURLSSLOPT_NO_PARTIALCHAIN</dt> 
<dd>Tells libcurl to not accept &quot;partial&quot; certificate chains, which it otherwise does by default. This option fails the certificate verification if the chain ends with an intermediate certificate and not with a root cert. <p>Works with OpenSSL and its forks (LibreSSL, BoringSSL, etc). (Added in 7.68.0)</p> <p>Works with Schannel if the user specified certificates to verify the peer. (Added in 8.15.0)</p> </dd> 
<dt>CURLSSLOPT_REVOKE_BEST_EFFORT</dt> 
<dd>Tells libcurl to ignore certificate revocation checks in case of missing or offline distribution points for those SSL backends where such behavior is present. This option is only supported for Schannel (the native Windows SSL library). If combined with <i>CURLSSLOPT_NO_REVOKE</i>, the latter takes precedence. (Added in 7.70.0)</dd> 
<dt>CURLSSLOPT_NATIVE_CA</dt> 
<dd>Tell libcurl to use the operating system's native CA store for certificate verification. This option is independent of other CA certificate locations set at run time or build time. Those locations are searched in addition to the native CA store. <p>Works with wolfSSL on Windows, Linux (Debian, Ubuntu, Gentoo, Fedora, RHEL), macOS, Android and iOS (added in 8.3.0); with GnuTLS (added in 8.5.0) and with OpenSSL and its forks (LibreSSL, BoringSSL, etc) on Windows (Added in 7.71.0).</p> <p>This works with Rustls on Windows, macOS, Android and iOS. On Linux it is equivalent to using the Mozilla CA certificate bundle. When used with Rustls _only_ the native CA store is consulted, not other locations set at run time or build time. (Added in 8.13.0)</p> </dd> 
<dt>CURLSSLOPT_AUTO_CLIENT_CERT</dt> 
<dd>Tell libcurl to automatically locate and use a client certificate for authentication, when requested by the server. This option is only supported for Schannel (the native Windows SSL library). Prior to 7.77.0 this was the default behavior in libcurl with Schannel. Since the server can request any certificate that supports client authentication in the OS certificate store it could be a privacy violation and unexpected. (Added in 7.77.0)</dd> 
<dt>CURLSSLOPT_EARLYDATA</dt> 
<dd>Tell libcurl to try sending application data as TLS1.3 early data. This option is supported for GnuTLS, wolfSSL, quictls and OpenSSL (but not BoringSSL or AWS-LC). It works on TCP and QUIC connections using ngtcp2. This option works on a best effort basis, in cases when it was not possible to send early data the request is resent normally post-handshake. This option does not work when using QUIC. (Added in 8.11.0 for GnuTLS and 8.13.0 for wolfSSL, quictls and OpenSSL)</dd>
</dl> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* weaken TLS only for use with silly servers */
    curl_easy_setopt(curl, CURLOPT_SSL_OPTIONS,
                     CURLSSLOPT_ALLOW_BEAST | CURLSSLOPT_NO_REVOKE);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLSSLOPT_</b>* macros became <i>long</i> types in 8.15.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.25.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PROXY_SSL_OPTIONS</b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_cipher_list/">CURLOPT_SSL_CIPHER_LIST</a></b>(3)</p>
