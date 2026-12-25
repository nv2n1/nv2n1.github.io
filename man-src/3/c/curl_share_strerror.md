---

title: "curl_share_strerror(3)"
name: "curl_share_strerror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_share_strerror/"
description: "curl_share_strerror – return string describing error code"
---

<p>curl_share_strerror – return string describing error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const char *curl_share_strerror(CURLSHcode errornum);</code></pre><h2>DESCRIPTION</h2>
<p>The <i><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a>(3)</i> function returns a string describing the <i>CURLSHcode</i> error code passed in the argument <i>errornum</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURLSHcode sh;
  CURLSH *share = curl_share_init();
  sh = curl_share_setopt(share, CURLSHOPT_SHARE, CURL_LOCK_DATA_CONNECT);
  if(sh)
    printf(&quot;Error: %s\n&quot;, curl_share_strerror(sh));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_strerror/">curl_multi_strerror</a></b>(3), <b>curl_url_strerror</b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
