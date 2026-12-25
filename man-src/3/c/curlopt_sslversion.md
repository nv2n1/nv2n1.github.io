---
title: "curlopt_sslversion(3)"
name: "curlopt_sslversion"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sslversion/"
description: "curlopt_sslversion – preferred TLS/SSL version"
---

<p>CURLOPT_SSLVERSION – preferred TLS/SSL version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SSLVERSION, long version);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter to control which version range of SSL/TLS versions to use.</p>
<p>The SSL and TLS versions have typically developed from the most insecure version to be more and more secure in this order through history: SSL v2, SSLv3, TLS v1.0, TLS v1.1, TLS v1.2 and the most recent TLS v1.3.</p>
<p>Use one of the available defines for this purpose. The available options are:</p>
<dl> 
<dt>CURL_SSLVERSION_DEFAULT</dt> 
<dd>The default acceptable version range. The minimum acceptable version is by default TLS v1.2 since 8.16.0 (unless the TLS library has a stricter rule).</dd> 
<dt>CURL_SSLVERSION_TLSv1</dt> 
<dd>TLS v1.0 or later</dd> 
<dt>CURL_SSLVERSION_SSLv2</dt> 
<dd>SSL v2 - refused</dd> 
<dt>CURL_SSLVERSION_SSLv3</dt> 
<dd>SSL v3 - refused</dd> 
<dt>CURL_SSLVERSION_TLSv1_0</dt> 
<dd>TLS v1.0 or later</dd> 
<dt>CURL_SSLVERSION_TLSv1_1</dt> 
<dd>TLS v1.1 or later</dd> 
<dt>CURL_SSLVERSION_TLSv1_2</dt> 
<dd>TLS v1.2 or later</dd> 
<dt>CURL_SSLVERSION_TLSv1_3</dt> 
<dd>TLS v1.3 or later</dd>
</dl>
<p>The maximum TLS version can be set by using <i>one</i> of the CURL_SSLVERSION_MAX_ macros below. It is also possible to OR <i>one</i> of the CURL_SSLVERSION_ macros with <i>one</i> of the CURL_SSLVERSION_MAX_ macros.</p>
<dl> 
<dt>CURL_SSLVERSION_MAX_DEFAULT</dt> 
<dd>The flag defines the maximum supported TLS version by libcurl, or the default value from the SSL library is used. libcurl uses a sensible default maximum, which was TLS v1.2 up to before 7.61.0 and is TLS v1.3 since then - assuming the TLS library support it.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_0</dt> 
<dd>The flag defines maximum supported TLS version as TLS v1.0.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_1</dt> 
<dd>The flag defines maximum supported TLS version as TLS v1.1.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_2</dt> 
<dd>The flag defines maximum supported TLS version as TLS v1.2.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_3</dt> 
<dd>The flag defines maximum supported TLS version as TLS v1.3.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURL_SSLVERSION_DEFAULT</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>All TLS backends support this option.</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* ask libcurl to use TLS version 1.0 or later */
    curl_easy_setopt(curl, CURLOPT_SSLVERSION, CURL_SSLVERSION_TLSv1);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>SSLv2 is disabled by default since 7.18.1. Other SSL versions availability may vary depending on which backend libcurl has been built to use.</p>
<p>SSLv3 is disabled by default since 7.39.0.</p>
<p>SSLv2 and SSLv3 are refused completely since curl 7.77.0</p>
<p>Since 8.10.0 wolfSSL is fully supported. Before 8.10.0 the MAX macros were not supported with wolfSSL and the other macros did not set a minimum, but restricted the TLS version to only the specified one.</p>
<p>Rustls support added in 8.10.0.</p>
<p><b>CURL_SSLVERSION_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a></b>(3), <b>CURLOPT_PROXY_SSLVERSION</b>(3), <b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>
