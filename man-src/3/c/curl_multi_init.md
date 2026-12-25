---

title: "curl_multi_init(3)"
name: "curl_multi_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_init/"
description: "curl_multi_init – create a multi handle"
---

<p>curl_multi_init – create a multi handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLM *curl_multi_init();</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a pointer to a <i>CURLM</i> handle to be used as input to all the other multi-functions, sometimes referred to as a multi handle in some places in the documentation. This init call MUST have a corresponding call to <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i> when the operation is complete.</p>
<p>By default, several caches are stored in and held by the multi handle: DNS cache, connection pool, TLS session ID cache and the TLS CA cert cache. All transfers using the same multi handle share these caches.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* init a multi stack */
  CURLM *multi = curl_multi_init();
  CURL *curl = curl_easy_init();
  CURL *curl2 = curl_easy_init();
  /* add individual transfers */
  curl_multi_add_handle(multi, curl);
  curl_multi_add_handle(multi, curl2);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>If this function returns NULL, something went wrong and you cannot use the other curl functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b>curl_multi_get_handles</b>(3)</p>
