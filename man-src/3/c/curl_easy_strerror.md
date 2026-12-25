---

title: "curl_easy_strerror(3)"
name: "curl_easy_strerror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_strerror/"
description: "curl_easy_strerror – return string describing error code"
---

<p>curl_easy_strerror – return string describing error code</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
const char *curl_easy_strerror(CURLcode errornum);</code></pre><h2>DESCRIPTION</h2>
<p>The <i><a href="/docs/linux/man/3-curl_easy_strerror/">curl_easy_strerror</a>(3)</i> function returns a string describing the CURLcode error code passed in the argument <i>errornum</i>.</p>
<p>Typically applications also appreciate <i><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a>(3)</i> for more specific error descriptions generated at runtime.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* set options */
    /* Perform the entire transfer */
    result = curl_easy_perform(curl);
    /* Check for errors */
    if(result != CURLE_OK)
      fprintf(stderr, &quot;curl_easy_perform() failed: %s\n&quot;,
              curl_easy_strerror(result));
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.0</p> <h2>RETURN VALUE</h2>
<p>A pointer to a null-terminated string.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_strerror/">curl_multi_strerror</a></b>(3), <b><a href="/docs/linux/man/3-curl_share_strerror/">curl_share_strerror</a></b>(3), <b>curl_url_strerror</b>(3), <b><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a></b>(3)</p>
