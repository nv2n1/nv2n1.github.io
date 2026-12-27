---
title: "CURLOPT_PROXY_SSLVERSION(3)"
name: "curlopt_proxy_sslversion"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxy_sslversion/"
description: "CURLOPT_PROXY_SSLVERSION – preferred HTTPS proxy TLS version"
---

<p>CURLOPT_PROXY_SSLVERSION – preferred HTTPS proxy TLS version</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXY_SSLVERSION,
                          long version);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter to control which version of SSL/TLS to attempt to use when connecting to an HTTPS proxy.</p>
<p>Use one of the available defines for this purpose. The available options are:</p>
<dl> 
<dt>CURL_SSLVERSION_DEFAULT</dt> 
<dd>The default action. This attempts to figure out the remote SSL protocol version.</dd> 
<dt>CURL_SSLVERSION_TLSv1</dt> 
<dd>TLSv1.x</dd> 
<dt>CURL_SSLVERSION_TLSv1_0</dt> 
<dd>TLSv1.0</dd> 
<dt>CURL_SSLVERSION_TLSv1_1</dt> 
<dd>TLSv1.1</dd> 
<dt>CURL_SSLVERSION_TLSv1_2</dt> 
<dd>TLSv1.2</dd> 
<dt>CURL_SSLVERSION_TLSv1_3</dt> 
<dd>TLSv1.3</dd>
</dl>
<p>The maximum TLS version can be set by using <i>one</i> of the CURL_SSLVERSION_MAX_ macros below. It is also possible to OR <i>one</i> of the CURL_SSLVERSION_ macros with <i>one</i> of the CURL_SSLVERSION_MAX_ macros. The MAX macros are not supported for wolfSSL.</p>
<dl> 
<dt>CURL_SSLVERSION_MAX_DEFAULT</dt> 
<dd>The flag defines the maximum supported TLS version as TLSv1.2, or the default value from the SSL library.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_0</dt> 
<dd>The flag defines maximum supported TLS version as TLSv1.0.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_1</dt> 
<dd>The flag defines maximum supported TLS version as TLSv1.1.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_2</dt> 
<dd>The flag defines maximum supported TLS version as TLSv1.2.</dd> 
<dt>CURL_SSLVERSION_MAX_TLSv1_3</dt> 
<dd>The flag defines maximum supported TLS version as TLSv1.3.</dd>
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
<p><b>CURL_SSLVERSION_</b>* macros became <i>long</i> types in 8.16.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ipresolve/">CURLOPT_IPRESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_use_ssl/">CURLOPT_USE_SSL</a></b>(3)</p>
