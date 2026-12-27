---
title: "CURLOPT_REQUEST_TARGET(3)"
name: "curlopt_request_target"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_request_target/"
description: "CURLOPT_REQUEST_TARGET – alternative target for this request"
---

<p>CURLOPT_REQUEST_TARGET – alternative target for this request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_REQUEST_TARGET, string);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a char pointer to string which libcurl uses in the upcoming request instead of the path as extracted from the URL.</p>
<p>libcurl passes on the verbatim string in its request without any filter or other safe guards. That includes white space and control characters.</p>
<p>Using this option multiple times makes the last set string override the previous ones. Set it to NULL to disable its use again.</p>
<p>The application does not have to keep the string around after setting this option.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/*&quot;);
    curl_easy_setopt(curl, CURLOPT_CUSTOMREQUEST, &quot;OPTIONS&quot;);
    /* issue an OPTIONS * request (no leading slash) */
    curl_easy_setopt(curl, CURLOPT_REQUEST_TARGET, &quot;*&quot;);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.55.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_customrequest/">CURLOPT_CUSTOMREQUEST</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a></b>(3), <b>CURLOPT_PATH_AS_IS</b>(3), <b><a href="/docs/linux/man/3-curlopt_url/">CURLOPT_URL</a></b>(3)</p>
