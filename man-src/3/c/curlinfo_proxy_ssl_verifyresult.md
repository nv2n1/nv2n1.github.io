---
title: "CURLINFO_PROXY_SSL_VERIFYRESULT(3)"
name: "curlinfo_proxy_ssl_verifyresult"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_proxy_ssl_verifyresult/"
description: "CURLINFO_PROXY_SSL_VERIFYRESULT – result of proxy certificate verification"
---

<p>CURLINFO_PROXY_SSL_VERIFYRESULT – result of proxy certificate verification</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PROXY_SSL_VERIFYRESULT,
                           long *result);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the result of the certificate verification that was requested (using the <i>CURLOPT_PROXY_SSL_VERIFYPEER(3)</i> option. This is only used for HTTPS proxies.</p>
<p>0 is a positive result. Non-zero is an error.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all TLS based protocols: HTTPS, FTPS, IMAPS, POP3S, SMTPS etc.</p>
<p>This option works only with the following TLS backends: GnuTLS and OpenSSL</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    long verifyresult;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;https://proxy.example:443&quot;);
    result = curl_easy_perform(curl);
    if(result != CURLE_OK) {
      printf(&quot;error: %s\n&quot;, curl_easy_strerror(result));
      curl_easy_cleanup(curl);
      return 1;
    }
    result = curl_easy_getinfo(curl, CURLINFO_PROXY_SSL_VERIFYRESULT,
                               &amp;verifyresult);
    if(result == CURLE_OK) {
      printf(&quot;The peer verification said %s\n&quot;,
             (verifyresult ? &quot;bad&quot; : &quot;fine&quot;));
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.52.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_SSL_VERIFYRESULT</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
