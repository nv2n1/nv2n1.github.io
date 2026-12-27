---
title: "libcurl-url(3)"
name: "libcurl-url"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcurl-url/"
description: "libcurl-url – URL interface overview"
---

<p>libcurl-url – URL interface overview</p> <h2>DESCRIPTION</h2>
<p>The URL interface provides functions for parsing and generating URLs.</p> <h2>INCLUDE</h2>
<p>You still only include &lt;curl/curl.h&gt; in your code.</p> <h2>CREATE</h2>
<p>Create a handle that holds URL info and resources with <i>curl_url(3)</i>:</p>
<pre>  CURLU *h = curl_url();</pre> <h2>CLEANUP</h2>
<p>When done with it, clean it up with <i>curl_url_cleanup(3)</i></p>
<pre>  curl_url_cleanup(h);</pre> <h2>DUPLICATE</h2>
<p>When you need a copy of a handle, duplicate it with <i>curl_url_dup(3)</i>:</p>
<pre>  CURLU *nh = curl_url_dup(h);</pre> <h2>PARSING</h2>
<p>By setting a URL to the handle with <i>curl_url_set(3)</i>, the URL is parsed and stored in the handle. If the URL is not syntactically correct it returns an error instead.</p>
<pre>  rc = curl_url_set(h, CURLUPART_URL,
                    &quot;https://example.com:449/foo/bar?name=moo&quot;, 0);</pre>
<p>The zero in the fourth argument is a bitmask for changing specific features.</p>
<p>If successful, this stores the URL in its individual parts within the handle.</p> <h2>REDIRECT</h2>
<p>When a handle already contains info about a URL, setting a relative URL makes it &quot;redirect&quot; to that.</p>
<pre>  rc = curl_url_set(h, CURLUPART_URL, &quot;../test?another&quot;, 0);</pre> <h2>GET URL</h2>
<p>The <b>CURLU</b> handle represents a URL and you can easily extract that with <i>curl_url_get(3)</i>:</p>
<pre>  char *url;
  rc = curl_url_get(h, CURLUPART_URL, &amp;url, 0);
  curl_free(url);</pre>
<p>The zero in the fourth argument is a bitmask for changing specific features.</p> <h2>GET PARTS</h2>
<p>When a URL has been parsed or parts have been set, you can extract those pieces from the handle at any time.</p>

<pre>  rc = curl_url_get(h, CURLUPART_FRAGMENT, &amp;fragment, 0);
  rc = curl_url_get(h, CURLUPART_HOST, &amp;host, 0);
  rc = curl_url_get(h, CURLUPART_PASSWORD, &amp;password, 0);
  rc = curl_url_get(h, CURLUPART_PATH, &amp;path, 0);
  rc = curl_url_get(h, CURLUPART_PORT, &amp;port, 0);
  rc = curl_url_get(h, CURLUPART_QUERY, &amp;query, 0);
  rc = curl_url_get(h, CURLUPART_SCHEME, &amp;scheme, 0);
  rc = curl_url_get(h, CURLUPART_USER, &amp;user, 0);
  rc = curl_url_get(h, CURLUPART_ZONEID, &amp;zoneid, 0);</pre>
<p>Extracted parts are not URL decoded unless the user also asks for it with the <i>CURLU_URLDECODE</i> flag set in the fourth bitmask argument.</p>
<p>Remember to free the returned string with <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> when you are done with it.</p> <h2>SET PARTS</h2>
<p>A user set individual URL parts, either after having parsed a full URL or instead of parsing such.</p>

<pre>  rc = curl_url_set(urlp, CURLUPART_FRAGMENT, &quot;anchor&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_HOST, &quot;www.example.com&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_PASSWORD, &quot;doe&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_PATH, &quot;/index.html&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_PORT, &quot;443&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_QUERY, &quot;name=john&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_SCHEME, &quot;https&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_USER, &quot;john&quot;, 0);
  rc = curl_url_set(urlp, CURLUPART_ZONEID, &quot;eth0&quot;, 0);</pre>
<p>Set parts are not URL encoded unless the user asks for it with the <i>CURLU_URLENCODE</i> flag.</p> <h2>CURLU_APPENDQUERY</h2>
<p>An application can append a string to the right end of the query part with the <i>CURLU_APPENDQUERY</i> flag to <i>curl_url_set(3)</i>.</p>
<p>Imagine a handle that holds the URL &quot;https://example.com/?shoes=2&quot;. An application can then add the string &quot;hat=1&quot; to the query part like this:</p>

<pre>  rc = curl_url_set(urlp, CURLUPART_QUERY, &quot;hat=1&quot;, CURLU_APPENDQUERY);</pre>
<p>It notices the lack of an ampersand (&amp;) separator and injects one, and the handle's full URL then equals &quot;https://example.com/?shoes=2&amp;hat=1&quot;.</p>
<p>The appended string can of course also get URL encoded on add, and if asked to URL encode, the encoding process skips the '=' character. For example, append &quot;candy=N&amp;N&quot; to what we already have, and URL encode it to deal with the ampersand in the data:</p>

<pre>  rc = curl_url_set(urlp, CURLUPART_QUERY, &quot;candy=N&amp;N&quot;,
                    CURLU_APPENDQUERY | CURLU_URLENCODE);</pre>
<p>Now the URL looks like</p>

<pre>  https://example.com/?shoes=2&amp;hat=1&amp;candy=N%26N</pre> <h2>NOTES</h2>
<p>A URL with a literal IPv6 address can be parsed even when IPv6 support is not enabled.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3), <b>curl_url</b>(3), <b>curl_url_cleanup</b>(3), <b>curl_url_dup</b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3), <b>curl_url_strerror</b>(3)</p>
