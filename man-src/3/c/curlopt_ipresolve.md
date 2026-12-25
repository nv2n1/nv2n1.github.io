---
title: "curlopt_ipresolve(3)"
name: "curlopt_ipresolve"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_ipresolve/"
description: "curlopt_ipresolve – IP protocol version to use"
---

<p>CURLOPT_IPRESOLVE – IP protocol version to use</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_IPRESOLVE, long resolve);</code></pre><h2>DESCRIPTION</h2>
<p>Allows an application to select what kind of IP addresses to use when establishing a connection or choosing one from the connection pool. This is interesting when using hostnames that resolve to more than one IP family.</p>
<p>If the URL provided for a transfer contains a numerical IP version as a host name, this option does not override or prohibit libcurl from using that IP version.</p>
<p>Available values for this option are:</p>
<dl> 
<dt>CURL_IPRESOLVE_WHATEVER</dt> 
<dd>Default, can use addresses of all IP versions that your system allows.</dd> 
<dt>CURL_IPRESOLVE_V4</dt> 
<dd>Uses only IPv4 addresses.</dd> 
<dt>CURL_IPRESOLVE_V6</dt> 
<dd>Uses only IPv6 addresses.</dd>
</dl> <h2>DEFAULT</h2>
<p>CURL_IPRESOLVE_WHATEVER</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* of all addresses example.com resolves to, only IPv6 ones are used */
    curl_easy_setopt(curl, CURLOPT_IPRESOLVE, CURL_IPRESOLVE_V6);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURL_IPRESOLVE_</b>* macros became <i>long</i> types in 8.15.0, before this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.8</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_http_version/">CURLOPT_HTTP_VERSION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sslversion/">CURLOPT_SSLVERSION</a></b>(3)</p>
