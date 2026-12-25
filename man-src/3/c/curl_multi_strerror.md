---

title: "curl_multi_strerror(3)"
name: "curl_multi_strerror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_strerror/"
description: "curl_multi_strerror – return string describing error code"
---

<p>curl_multi_strerror – return string describing error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const char *curl_multi_strerror(CURLMcode errornum);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a string describing the <i>CURLMcode</i> error code passed in the argument <i>errornum</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  int still_running;
  CURLM *multi = curl_multi_init();
  CURLMcode mresult = curl_multi_perform(multi, &amp;still_running);
  if(mresult)
    printf(&quot;error: %s\n&quot;, curl_multi_strerror(mresult));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a></b>(3), <b>curl_url_strerror</b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
