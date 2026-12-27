---
title: "CURLINFO_PROXYAUTH_USED(3)"
name: "curlinfo_proxyauth_used"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_proxyauth_used/"
description: "CURLINFO_PROXYAUTH_USED – HTTP proxy authentication method"
---

<p>CURLINFO_PROXYAUTH_USED – HTTP proxy authentication method</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PROXYAUTH_USED, long *authp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive a bitmask indicating the authentication method that was used in the previous request done over an HTTP proxy. The meaning of the possible bits is explained in the <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> option for <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p>
<p>The returned value has zero or one bit set.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://proxy.example&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYAUTH,
                     CURLAUTH_BASIC | CURLAUTH_DIGEST);
    curl_easy_setopt(curl, CURLOPT_PROXYUSERNAME, &quot;shrek&quot;);
    curl_easy_setopt(curl, CURLOPT_PROXYPASSWORD, &quot;swamp&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long auth;
      result = curl_easy_getinfo(curl, CURLINFO_PROXYAUTH_USED, &amp;auth);
      if(result == CURLE_OK) {
        if(!auth)
          printf(&quot;No auth used\n&quot;);
        else {
          if(auth == CURLAUTH_DIGEST)
            printf(&quot;Used Digest proxy authentication\n&quot;);
          else
            printf(&quot;Used Basic proxy authentication\n&quot;);
        }
      }
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.12.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_HTTPAUTH_USED</b>(3), <b>CURLINFO_PROXYAUTH_AVAIL</b>(3), <b><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a></b>(3)</p>
