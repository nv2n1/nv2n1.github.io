---
title: "CURLINFO_EFFECTIVE_URL(3)"
name: "curlinfo_effective_url"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_effective_url/"
description: "CURLINFO_EFFECTIVE_URL – last used URL"
---

<p>CURLINFO_EFFECTIVE_URL – last used URL</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_EFFECTIVE_URL, char **urlp);</code></pre><h2>DESCRIPTION</h2>
<p>Pass in a pointer to a char pointer and get the last used effective URL.</p>
<p>In cases when you have asked libcurl to follow redirects, it may not be the same value you set with <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i>.</p>
<p>The <b>urlp</b> pointer is NULL or points to private memory. You <b>must not</b> free it. It memory gets freed automatically when you call <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> on the corresponding curl handle.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      char *url = NULL;
      curl_easy_getinfo(curl, CURLINFO_EFFECTIVE_URL, &amp;url);
      if(url)
        printf(&quot;Redirect to: %s\n&quot;, url);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.4</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_followlocation/">CURLOPT_FOLLOWLOCATION</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
