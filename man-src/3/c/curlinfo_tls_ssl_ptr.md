---
title: "CURLINFO_TLS_SSL_PTR(3)"
name: "curlinfo_tls_ssl_ptr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_tls_ssl_ptr/"
description: "CURLINFO_TLS_SSL_PTR – TLS session info"
---

<p>CURLINFO_TLS_SSL_PTR – TLS session info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_TLS_SSL_PTR,
                           struct curl_tlssessioninfo **session);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a <i>struct curl_tlssessioninfo </i>*. The pointer is initialized to refer to a <i>struct curl_tlssessioninfo </i>* that contains an enum indicating the SSL library used for the handshake and a pointer to the respective internal TLS session structure of this underlying SSL library.</p>
<p>This option may be useful for example to extract certificate information in a format convenient for further processing, such as manual validation. Refer to the <b>LIMITATIONS</b> section.</p>

<pre>struct curl_tlssessioninfo {
  curl_sslbackend backend;
  void *internals;
};</pre>
<p>The <i>backend</i> struct member is one of these defines: CURLSSLBACKEND_NONE (when built without TLS support), CURLSSLBACKEND_WOLFSSL, CURLSSLBACKEND_SECURETRANSPORT, CURLSSLBACKEND_GNUTLS, CURLSSLBACKEND_MBEDTLS, CURLSSLBACKEND_NSS, CURLSSLBACKEND_OPENSSL or CURLSSLBACKEND_SCHANNEL. (Note that the OpenSSL forks are all reported as OpenSSL here.)</p>
<p>The <i>internals</i> struct member points to a TLS library specific pointer for the active (&quot;in use&quot;) SSL connection, with the following underlying types:</p>
<dl> 
<dt>GnuTLS</dt> 
<dd><b>gnutls_session_t</b></dd> 
<dt>OpenSSL</dt> 
<dd><i>CURLINFO_TLS_SESSION(3)</i>: <b>SSL_CTX </b>* <p><i>CURLINFO_TLS_SSL_PTR(3)</i>: <b>SSL </b>*</p> </dd> 
<dt>mbedTLS</dt> 
<dd><b>mbedTLS_ssl_context </b>*</dd> 
<dt>Secure Channel</dt> 
<dd><b>CtxtHandle </b>*</dd> 
<dt>wolfSSL</dt> 
<dd><b>SSL </b>*</dd>
</dl>
<p>If the <i>internals</i> pointer is NULL then either the SSL backend is not supported, an SSL session has not yet been established or the connection is no longer associated with the easy handle (e.g. <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> has returned).</p> <h2>LIMITATIONS</h2>
<p>This option has some limitations that could make it unsafe when it comes to the manual verification of certificates.</p>
<p>This option only retrieves the first in-use SSL session pointer for your easy handle, however your easy handle may have more than one in-use SSL session if using FTP over SSL. That is because the FTP protocol has a control channel and a data channel and one or both may be over SSL. Currently there is no way to retrieve a second in-use SSL session associated with an easy handle.</p>
<p>This option has not been thoroughly tested with clear text protocols that can be upgraded/downgraded to/from SSL: FTP, SMTP, POP3, IMAP when used with <i><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a>(3)</i>. Though you can to retrieve the SSL pointer, it is possible that before you can do that, data (including auth) may have already been sent over a connection after it was upgraded.</p>
<p>Renegotiation. If unsafe renegotiation or renegotiation in a way that the certificate is allowed to change is allowed by your SSL library this may occur and the certificate may change, and data may continue to be sent or received after renegotiation but before you are able to get the (possibly) changed SSL pointer, with the (possibly) changed certificate information.</p>
<p>Instead of using this option to poll for certificate changes use <i><a href="/docs/linux/man/3-curlopt_ssl_ctx_function/">CURLOPT_SSL_CTX_FUNCTION</a>(3)</i> to set a verification callback, if supported. That is safer and does not suffer from any of the problems above.</p>
<p>How are you using this option? Are you affected by any of these limitations? Please let us know by making a comment at https://github.com/curl/curl/issues/685</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Schannel, mbedTLS and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>#include &lt;curl/curl.h&gt;
#include &lt;openssl/ssl.h&gt;
CURL *curl;
static size_t wf(char *ptr, size_t size, size_t nmemb, void *stream)
{
  const struct curl_tlssessioninfo *info = NULL;
  CURLcode result = curl_easy_getinfo(curl, CURLINFO_TLS_SSL_PTR, &amp;info);
  if(info &amp;&amp; !result) {
    if(CURLSSLBACKEND_OPENSSL == info-&gt;backend) {
      printf(&quot;OpenSSL ver. %s\n&quot;, SSL_get_version((SSL*)info-&gt;internals));
    }
  }
  return size * nmemb;
}
int main(int argc, char **argv)
{
  CURLcode result;
  curl = curl_easy_init();
  if(curl) {
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_WRITEFUNCTION, wf);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  return result;
}</pre> <h2>HISTORY</h2>
<p>This option supersedes <i>CURLINFO_TLS_SESSION(3)</i> which was added in 7.34.0. This option is exactly the same as that option except in the case of OpenSSL.</p>
<p>Non-OpenSSL support was added in 7.48.0.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.48.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_TLS_SESSION</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
