---
title: "CURLOPT_CA_CACHE_TIMEOUT(3)"
name: "curlopt_ca_cache_timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ca_cache_timeout/"
description: "CURLOPT_CA_CACHE_TIMEOUT – life-time for cached certificate stores"
---

<p>CURLOPT_CA_CACHE_TIMEOUT – life-time for cached certificate stores</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CA_CACHE_TIMEOUT, long age);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long, this sets the timeout in seconds. This tells libcurl the maximum time any cached CA certificate store it has in memory may be kept and reused for new connections. Once the timeout has expired, a subsequent fetch requiring a CA certificate has to reload it.</p>
<p>Building a CA certificate store from a <i><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a>(3)</i> file is a slow operation so curl may cache the generated certificate store internally to speed up future connections.</p>
<p>Set the timeout to zero to completely disable caching, or set to -1 to retain the cached store remain forever. By default, libcurl caches this info for 24 hours.</p> <h2>DEFAULT</h2>
<p>86400 (24 hours)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS, OpenSSL, Schannel and wolfSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* only reuse certificate stores for a short time */
    curl_easy_setopt(curl, CURLOPT_CA_CACHE_TIMEOUT, 60L);
    result = curl_easy_perform(curl);
    /* in this second request, the cache is not used if more than
       sixty seconds passed since the previous connection */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p>This option is supported by OpenSSL and its forks (since 7.87.0), Schannel (since 8.5.0), wolfSSL (since 8.9.0) and GnuTLS (since 8.9.0).</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.87.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cainfo/">CURLOPT_CAINFO</a></b>(3), <b>CURLOPT_CAINFO_BLOB</b>(3), <b><a href="/docs/linux/man/3-curlopt_capath/">CURLOPT_CAPATH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifyhost/">CURLOPT_SSL_VERIFYHOST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_ssl_verifypeer/">CURLOPT_SSL_VERIFYPEER</a></b>(3)</p>
