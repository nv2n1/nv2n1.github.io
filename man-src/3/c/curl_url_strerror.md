---
title: "curl_url_strerror(3)"
name: "curl_url_strerror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_url_strerror/"
description: "curl_url_strerror – return string describing error code"
---

<p>curl_url_strerror – return string describing error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const char *curl_url_strerror(CURLUcode errornum);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a string describing the CURLUcode error code passed in the argument <i>errornum</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLUcode rc;
  CURLU *url = curl_url();
  rc = curl_url_set(url, CURLUPART_URL, &quot;https://example.com&quot;, 0);
  if(rc)
    printf(&quot;URL error: %s\n&quot;, curl_url_strerror(rc));
  curl_url_cleanup(url);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.80.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_strerror/">curl_multi_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a></b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
