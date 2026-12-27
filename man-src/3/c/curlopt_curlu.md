---
title: "CURLOPT_CURLU(3)"
name: "curlopt_curlu"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_curlu/"
description: "CURLOPT_CURLU – URL in URL handle format"
---

<p>CURLOPT_CURLU – URL in URL handle format</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CURLU, CURLU *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass in a pointer to the <i>URL</i> handle to work with. The parameter should be a <i>CURLU pointer</i>. Setting <i>CURLOPT_CURLU(3)</i> explicitly overrides <i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i>.</p>
<p><i><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a>(3)</i> or <i>CURLOPT_CURLU(3)</i> <b>must</b> be set before a transfer is started.</p>
<p>libcurl uses this handle and its contents read-only and does not change its contents. An application can update the contents of the URL handle after a transfer is done and if the same handle is used in a subsequent request the updated contents is used.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  CURLU *urlp = curl_url();
  if(curl) {
    CURLcode result;
    CURLUcode ret;
    ret = curl_url_set(urlp, CURLUPART_URL, &quot;https://example.com&quot;, 0);
    curl_easy_setopt(curl, CURLOPT_CURLU, urlp);
    result = curl_easy_perform(curl);
    curl_url_cleanup(urlp);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.63.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3), <b>curl_url</b>(3), <b>curl_url_cleanup</b>(3), <b>curl_url_dup</b>(3), <b>curl_url_get</b>(3), <b>curl_url_set</b>(3), <b>curl_url_strerror</b>(3)</p>
