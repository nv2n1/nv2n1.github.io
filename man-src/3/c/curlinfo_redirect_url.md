---
title: "CURLINFO_REDIRECT_URL(3)"
name: "curlinfo_redirect_url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_redirect_url/"
description: "CURLINFO_REDIRECT_URL – URL a redirect would go to"
---

<p>CURLINFO_REDIRECT_URL – URL a redirect would go to</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_REDIRECT_URL, char **urlp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a char pointer to receive the URL a redirect <i>would</i> take you to if you would enable <i><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a>(3)</i>. This can come handy if you think using the built-in libcurl redirect logic is not good enough for you but you would still prefer to avoid implementing all the logic of figuring out the new URL.</p>
<p>This URL is also set if the <i><a href="/docs/linux/man/3-curlopt_maxredirs/">CURLOPT_MAXREDIRS</a>(3)</i> limit prevented a redirect to happen.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      char *url = NULL;
      curl_easy_getinfo(curl, CURLINFO_REDIRECT_URL, &amp;url);
      if(url)
        printf(&quot;Redirect to: %s\n&quot;, url);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.18.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_REDIRECT_COUNT</b>(3), <b>CURLINFO_REDIRECT_TIME_T</b>(3), <b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
