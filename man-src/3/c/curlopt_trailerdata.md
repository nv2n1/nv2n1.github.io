---
title: "CURLOPT_TRAILERDATA(3)"
name: "curlopt_trailerdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_trailerdata/"
description: "CURLOPT_TRAILERDATA – pointer passed to trailing headers callback"
---

<p>CURLOPT_TRAILERDATA – pointer passed to trailing headers callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_TRAILERDATA, void *userdata);</code></pre><h2>DESCRIPTION</h2>
<p>Data pointer to be passed to the HTTP trailer callback function.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>struct MyData {
  void *custom;
};
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    struct MyData data;
    curl_easy_setopt(curl, CURLOPT_TRAILERDATA, &amp;data);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.64.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_TRAILERFUNCTION</b>(3), <b><a href="/docs/linux/man/3-curlopt_writefunction/">CURLOPT_WRITEFUNCTION</a></b>(3)</p>
