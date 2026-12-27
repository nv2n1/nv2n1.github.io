---
title: "CURLINFO_HTTP_CONNECTCODE(3)"
name: "curlinfo_http_connectcode"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_http_connectcode/"
description: "CURLINFO_HTTP_CONNECTCODE – CONNECT response code"
---

<p>CURLINFO_HTTP_CONNECTCODE – CONNECT response code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_HTTP_CONNECTCODE, long *p);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive the last received HTTP proxy response code to a CONNECT request. The returned value is zero if no such response code was available.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* typically CONNECT is used to do HTTPS over HTTP proxies */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://127.0.0.1&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long code;
      result = curl_easy_getinfo(curl, CURLINFO_HTTP_CONNECTCODE, &amp;code);
      if(!result &amp;&amp; code)
        printf(&quot;The CONNECT response code: %03ld\n&quot;, code);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_RESPONSE_CODE</b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
