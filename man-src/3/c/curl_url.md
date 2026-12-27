---
title: "curl_url(3)"
name: "curl_url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_url/"
description: "curl_url – create a URL handle"
---

<p>curl_url – create a URL handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLU *curl_url();</code></pre><h2>DESCRIPTION</h2>
<p>This function allocates a URL object and returns a <i>CURLU</i> handle for it, to be used as input to all other URL API functions.</p>
<p>This is a handle to a URL object that holds or can hold URL components for a single URL. When the object is first created, there is of course no components stored. They are then set in the object with the <i>curl_url_set(3)</i> function.</p>
<p>The object must be destroyed with a call to <i>curl_url_cleanup(3)</i> when no longer needed.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLUcode rc;
  CURLU *url = curl_url();
  rc = curl_url_set(url, CURLUPART_URL, &quot;https://example.com&quot;, 0);
  if(!rc) {
    char *scheme;
    rc = curl_url_get(url, CURLUPART_SCHEME, &amp;scheme, 0);
    if(!rc) {
      printf(&quot;the scheme is %s\n&quot;, scheme);
      curl_free(scheme);
    }
    curl_url_cleanup(url);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.62.0</p> <h2>RETURN VALUE</h2>
<p>Returns a <b>CURLU </b>* if successful, or NULL if out of memory.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_CURLU</b>(3), <b>curl_url_cleanup</b>(3), <b>curl_url_dup</b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3), <b>curl_url_strerror</b>(3)</p>
