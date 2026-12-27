---
title: "curl_url_cleanup(3)"
name: "curl_url_cleanup"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_url_cleanup/"
description: "curl_url_cleanup – free the URL handle"
---

<p>curl_url_cleanup – free the URL handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_url_cleanup(CURLU *handle);</code></pre><h2>DESCRIPTION</h2>
<p>Frees all the resources associated with the given <i>CURLU</i> handle.</p>
<p>Passing in a NULL pointer in <i>handle</i> makes this function return immediately with no action.</p>
<p>Any use of the <b>handle</b> after this function has been called and have returned, is illegal.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLU *url = curl_url();
  curl_url_set(url, CURLUPART_URL, &quot;https://example.com&quot;, 0);
  curl_url_cleanup(url);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p>none</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_CURLU</b>(3), <b>curl_url</b>(3), <b>curl_url_dup</b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3)</p>
