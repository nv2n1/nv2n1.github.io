---
title: "curlopt_nobody(3)"
name: "curlopt_nobody"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_nobody/"
description: "curlopt_nobody – do the download request without getting the body"
---

<p>CURLOPT_NOBODY – do the download request without getting the body</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_NOBODY, long opt);</code></pre><h2>DESCRIPTION</h2>
<p>A long parameter set to 1 tells libcurl to not include the body-part in the output when doing what would otherwise be a download. For HTTP(S), this makes libcurl do a HEAD request. For most other protocols it means not asking to transfer the body data.</p>
<p>For HTTP operations when <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i> has been set, disabling this option (with 0) makes it a GET again - only if the method is still set to be HEAD. The proper way to get back to a GET request is to set <i><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a>(3)</i> and for other methods, use the POST or UPLOAD options.</p>
<p>Enabling <i><a href="/docs/linux/man/3-curlopt_nobody/">CURLOPT_NOBODY</a>(3)</i> means asking for a download without a body.</p>
<p>If you do a transfer with HTTP that involves a method other than HEAD, you get a body (unless the resource and server sends a zero byte body for the specific URL you request).</p> <h2>DEFAULT</h2>
<p>0, the body is transferred</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* get us the resource without a body - use HEAD */
    curl_easy_setopt(curl, CURLOPT_NOBODY, 1L);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_httpget/">CURLOPT_HTTPGET</a></b>(3), <b>CURLOPT_MIMEPOST</b>(3), <b><a href="/docs/linux/man/3-curlopt_postfields/">CURLOPT_POSTFIELDS</a></b>(3), <b>CURLOPT_REQUEST_TARGET</b>(3), <b><a href="/docs/linux/man/3-curlopt_upload/">CURLOPT_UPLOAD</a></b>(3)</p>
