---
title: "curl_url_dup(3)"
name: "curl_url_dup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_url_dup/"
description: "curl_url_dup – duplicate a URL handle"
---

<p>curl_url_dup – duplicate a URL handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLU *curl_url_dup(const CURLU *inhandle);</code></pre><h2>DESCRIPTION</h2>
<p>Duplicates the URL object the input <i>CURLU</i> <i>inhandle</i> identifies and returns a pointer to the copy as a new <i>CURLU</i> handle. The new handle also needs to be freed with <i>curl_url_cleanup(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLUcode rc;
  CURLU *url = curl_url();
  CURLU *url2;
  rc = curl_url_set(url, CURLUPART_URL, &quot;https://example.com&quot;, 0);
  if(!rc) {
    url2 = curl_url_dup(url); /* clone it */
    curl_url_cleanup(url2);
  }
  curl_url_cleanup(url);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to a new <i>CURLU</i> handle or NULL if out of memory.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_CURLU</b>(3), <b>curl_url</b>(3), <b>curl_url_cleanup</b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3)</p>
