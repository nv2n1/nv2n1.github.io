---

title: "curl_free(3)"
name: "curl_free"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_free/"
description: "curl_free – reclaim memory that has been obtained through a libcurl call"
---

<p>curl_free – reclaim memory that has been obtained through a libcurl call</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_free(void *ptr);</code></pre><h2>DESCRIPTION</h2>
<p>curl_free reclaims memory that has been obtained through a libcurl call. Use <i><a href="/docs/linux/man/3-curl_free/">curl_free</a>(3)</i> instead of free() to avoid anomalies that can result from differences in memory management between your application and libcurl.</p>
<p>Passing in a NULL pointer in <i>ptr</i> makes this function return immediately with no action.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  char *width = curl_getenv(&quot;COLUMNS&quot;);
  if(width) {
    /* it was set */
    curl_free(width);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>None</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_escape/">curl_easy_escape</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_unescape/">curl_easy_unescape</a></b>(3)</p>
