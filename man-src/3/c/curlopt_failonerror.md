---
title: "curlopt_failonerror(3)"
name: "curlopt_failonerror"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_failonerror/"
description: "curlopt_failonerror – request failure on HTTP response >= 400"
---

<p>CURLOPT_FAILONERROR – request failure on HTTP response &gt;= 400</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_FAILONERROR, long fail);</code></pre><h2>DESCRIPTION</h2>
<p>A long parameter set to 1 tells the library to fail the request if the HTTP code returned is equal to or larger than 400. The default action would be to return the page normally, ignoring that code.</p>
<p>This method is not fail-safe and there are occasions where non-successful response codes slip through, especially when authentication is involved (response codes 401 and 407).</p>
<p>You might get some amounts of headers transferred before this situation is detected, like when a &quot;100-continue&quot; is received as a response to a POST/PUT and a 401 or 407 is received immediately afterwards.</p>
<p>When this option is used and an error is detected, it causes the connection to get closed and <i>CURLE_HTTP_RETURNED_ERROR</i> is returned.</p> <h2>DEFAULT</h2>
<p>0, do not fail on error</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    curl_easy_setopt(curl, CURLOPT_FAILONERROR, 1L);
    result = curl_easy_perform(curl);
    if(result == CURLE_HTTP_RETURNED_ERROR) {
      /* an HTTP response error problem */
    }
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLINFO_RESPONSE_CODE</b>(3), <b><a href="/docs/linux/man/3-curlopt_http200aliases/">CURLOPT_HTTP200ALIASES</a></b>(3), <b>CURLOPT_KEEP_SENDING_ON_ERROR</b>(3)</p>
