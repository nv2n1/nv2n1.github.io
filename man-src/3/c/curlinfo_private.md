---
title: "CURLINFO_PRIVATE(3)"
name: "curlinfo_private"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlinfo_private/"
description: "CURLINFO_PRIVATE – private pointer"
---

<p>CURLINFO_PRIVATE – private pointer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_getinfo(CURL *handle, CURLINFO_PRIVATE, char **private);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to a char pointer to receive the pointer to the private data associated with the curl handle (set with the <i><a href="/docs/linux/man/3-curlopt_private/">CURLOPT_PRIVATE</a>(3)</i>). Please note that for internal reasons, the value is returned as a char pointer, although effectively being a 'void *'.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    void *pointer = (void *)0x2345454;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    /* set the private pointer */
    curl_easy_setopt(curl, CURLOPT_PRIVATE, pointer);
    result = curl_easy_perform(curl);
    /* extract the private pointer again */
    result = curl_easy_getinfo(curl, CURLINFO_PRIVATE, &amp;pointer);
    if(result != CURLE_OK)
      printf(&quot;error: %s\n&quot;, curl_easy_strerror(result));
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_private/">CURLOPT_PRIVATE</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
