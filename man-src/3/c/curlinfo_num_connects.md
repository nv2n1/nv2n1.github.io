---
title: "CURLINFO_NUM_CONNECTS(3)"
name: "curlinfo_num_connects"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_num_connects/"
description: "CURLINFO_NUM_CONNECTS – number of created connections"
---

<p>CURLINFO_NUM_CONNECTS – number of created connections</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_NUM_CONNECTS, long *nump);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a long to receive how many new connections libcurl had to create to achieve the previous transfer (only the successful connects are counted). Combined with <i>CURLINFO_REDIRECT_COUNT(3)</i> you are able to know how many times libcurl successfully reused existing connection(s) or not. See the connection options of <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> to see how libcurl tries to make persistent connections to save time.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_FOLLOWLOCATION, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_OK) {
      long connects;
      result = curl_easy_getinfo(curl, CURLINFO_NUM_CONNECTS, &amp;connects);
      if(result == CURLE_OK)
        printf(&quot;It needed %ld connects\n&quot;, connects);
    }
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
