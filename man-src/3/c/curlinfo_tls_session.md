---
title: "CURLINFO_TLS_SESSION(3)"
name: "curlinfo_tls_session"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_tls_session/"
description: "CURLINFO_TLS_SESSION – TLS session info"
---

<p>CURLINFO_TLS_SESSION – TLS session info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_TLS_SESSION,
                           struct curl_tlssessioninfo **session);</code></pre><h2>DESCRIPTION</h2>
<p><b>This option has been superseded</b> by <i>CURLINFO_TLS_SSL_PTR(3)</i>.</p>
<p>This option is exactly the same as <i>CURLINFO_TLS_SSL_PTR(3)</i> except in the case of OpenSSL and wolfSSL. If the session <i>backend</i> is CURLSSLBACKEND_OPENSSL the session <i>internals</i> pointer varies depending on the option:</p>
<dl> 
<dt>OpenSSL</dt> 
<dd><i>CURLINFO_TLS_SESSION(3)</i> OpenSSL session <i>internals</i> is <b>SSL_CTX </b>*. <p><i>CURLINFO_TLS_SSL_PTR(3)</i> OpenSSL session <i>internals</i> is <b>SSL </b>*.</p> <p>You can obtain an <b>SSL_CTX</b> pointer from an SSL pointer using OpenSSL function <i>SSL_get_SSL_CTX(3)</i>. Therefore unless you need compatibility with older versions of libcurl use <i>CURLINFO_TLS_SSL_PTR(3)</i>. Refer to that document for more information.</p> </dd> 
<dt>wolfSSL</dt> 
<dd><i>CURLINFO_TLS_SESSION(3)</i> wolfSSL session <i>internals</i> is <b>WOLFSSL_CTX </b>*. <p><i>CURLINFO_TLS_SSL_PTR(3)</i> wolfSSL session <i>internals</i> is <b>WOLFSSL </b>*.</p> <p>You can obtain an <b>WOLFSSL_CTX</b> pointer from an SSL pointer using wolfSSL function <i>wolfSSL_get_SSL_CTX(3)</i>. Therefore unless you need compatibility with older versions of libcurl use <i>CURLINFO_TLS_SSL_PTR(3)</i>. Refer to that document for more information.</p> </dd>
</dl> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS and OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    struct curl_tlssessioninfo *tls;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result != CURLE_OK)
      printf(&quot;error: %s\n&quot;, curl_easy_strerror(result));
    curl_easy_getinfo(curl, CURLINFO_TLS_SESSION, &amp;tls);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>DEPRECATED</h2>
<p>Deprecated since 7.48.0</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.34.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_TLS_SSL_PTR</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
