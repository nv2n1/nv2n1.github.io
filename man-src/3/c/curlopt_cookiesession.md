---
title: "curlopt_cookiesession(3)"
name: "curlopt_cookiesession"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_cookiesession/"
description: "curlopt_cookiesession – start a new cookie session"
---

<p>CURLOPT_COOKIESESSION – start a new cookie session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_COOKIESESSION, long init);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long set to 1 to mark this as a new cookie &quot;session&quot;. It forces libcurl to ignore all cookies it is about to load that are &quot;session cookies&quot; from the previous session. By default, libcurl always loads all cookies, independent if they are session cookies or not. Session cookies are cookies without expiry date and they are meant to be alive and existing for this &quot;session&quot; only.</p>
<p>A &quot;session&quot; is usually defined in browser land for as long as you have your browser up, more or less. libcurl needs the application to use this option to tell it when a new session starts, otherwise it assumes everything is still in the same session.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* new &quot;session&quot;, do not load session cookies */
    curl_easy_setopt(curl, CURLOPT_COOKIESESSION, 1L);
    /* get the (non session) cookies from this file */
    curl_easy_setopt(curl, CURLOPT_COOKIEFILE, &quot;/tmp/cookies.txt&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_cookie/">CURLOPT_COOKIE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiefile/">CURLOPT_COOKIEFILE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_cookiejar/">CURLOPT_COOKIEJAR</a></b>(3)</p>
