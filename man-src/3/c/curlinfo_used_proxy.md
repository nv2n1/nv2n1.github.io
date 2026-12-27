---
title: "CURLINFO_USED_PROXY(3)"
name: "curlinfo_used_proxy"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_used_proxy/"
description: "CURLINFO_USED_PROXY – whether the transfer used a proxy"
---

<p>CURLINFO_USED_PROXY – whether the transfer used a proxy</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_USED_PROXY,
                           long *authp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long. It gets set to zero set if no proxy was used in the previous transfer or a non-zero value if a proxy was used.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(int argc, char *argv[])
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, argv[1]);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://127.0.0.1:80&quot;);
    curl_easy_setopt(curl, CURLOPT_NOPROXY, &quot;example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      /* extract the available proxy authentication types */
      long used;
      result = curl_easy_getinfo(curl, CURLINFO_USED_PROXY, &amp;used);
      if(result == CURLE_OK) {
        printf(&quot;The proxy was %sused\n&quot;, used ? &quot;&quot; : &quot;NOT &quot;);
      }
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.7.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_noproxy/">CURLOPT_NOPROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
