---
title: "curlopt_proxyauth(3)"
name: "curlopt_proxyauth"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_proxyauth/"
description: "curlopt_proxyauth – HTTP proxy authentication methods"
---

<p>CURLOPT_PROXYAUTH – HTTP proxy authentication methods</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PROXYAUTH, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long as parameter, which is set to a bitmask, to tell libcurl which HTTP authentication method(s) you want it to use for your proxy authentication. If more than one bit is set, libcurl first queries the site to see what authentication methods it supports and then it picks the best one you allow it to use. For some methods, this induces an extra network round-trip. Set the actual name and password with the <i><a href="/docs/linux/man/3-curlopt_proxyuserpwd/">CURLOPT_PROXYUSERPWD</a>(3)</i> option.</p>
<p>The bitmask can be constructed by the bits listed and described in the <i><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a>(3)</i> man page.</p> <h2>DEFAULT</h2>
<p>CURLAUTH_BASIC</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* use this proxy */
    curl_easy_setopt(curl, CURLOPT_PROXY, &quot;http://local.example.com:1080&quot;);
    /* allow whatever auth the proxy speaks */
    curl_easy_setopt(curl, CURLOPT_PROXYAUTH, CURLAUTH_ANY);
    /* set the proxy credentials */
    curl_easy_setopt(curl, CURLOPT_PROXYUSERPWD, &quot;james:007&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>HISTORY</h2>
<p><b>CURLAUTH_</b>* macros became <i>long</i> types in 7.26.0, prior to this version a <i>long</i> cast was necessary when passed to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpauth/">CURLOPT_HTTPAUTH</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxy/">CURLOPT_PROXY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyport/">CURLOPT_PROXYPORT</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxytype/">CURLOPT_PROXYTYPE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_proxyuserpwd/">CURLOPT_PROXYUSERPWD</a></b>(3)</p>
