---
title: "curlopt_private(3)"
name: "curlopt_private"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_private/"
description: "curlopt_private – store a private pointer"
---

<p>CURLOPT_PRIVATE – store a private pointer</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_PRIVATE, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a void * as parameter, pointing to data that should be associated with this curl handle. The pointer can subsequently be retrieved using <i><a href="/docs/linux/man/3-curl_easy_getinfo/">curl_easy_getinfo</a>(3)</i> with the <i>CURLINFO_PRIVATE(3)</i> option. libcurl itself never does anything with this data.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct private {
  void *custom;
};
int main(void)
{
  CURL *curl = curl_easy_init();
  struct private secrets;
  if(curl) {
    CURLcode result;
    struct private *extracted;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* store a pointer to our private struct */
    curl_easy_setopt(curl, CURLOPT_PRIVATE, &amp;secrets);
    result = curl_easy_perform(curl);
    /* we can extract the private pointer again too */
    curl_easy_getinfo(curl, CURLINFO_PRIVATE, &amp;extracted);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.10.3</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_PRIVATE</b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3)</p>
