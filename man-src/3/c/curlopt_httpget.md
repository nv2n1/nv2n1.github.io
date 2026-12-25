---
title: "curlopt_httpget(3)"
name: "curlopt_httpget"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_httpget/"
description: "curlopt_httpget – ask for an HTTP GET request"
---

<p>CURLOPT_HTTPGET – ask for an HTTP GET request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HTTPGET, long useget);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. If <i>useget</i> is 1, this forces the HTTP request to get back to using GET. Usable if a POST, HEAD, PUT, etc has been used previously using the same curl <i>handle</i>.</p>
<p>When setting <i><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a>(3)</i> to 1, libcurl automatically sets <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i> to 0 and <i><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a>(3)</i> to 0.</p>
<p>Setting this option to zero has no effect. Applications need to explicitly select which HTTP request method to use, they cannot deselect a method. To reset a handle to default method, consider <i><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* use a GET to fetch this */
    curl_easy_setopt(curl, CURLOPT_HTTPGET, 1L);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.8.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_post/">CURLOPT_POST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a></b>(3)</p>
