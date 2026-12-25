---
title: "curlopt_verbose(3)"
name: "curlopt_verbose"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_verbose/"
description: "curlopt_verbose – verbose mode"
---

<p>CURLOPT_VERBOSE – verbose mode</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_VERBOSE, long onoff);</code></pre><h2>DESCRIPTION</h2>
<p>Set the <i>onoff</i> parameter to 1 to make the library display a lot of verbose information about its operations on this <i>handle</i>. Useful for libcurl and/or protocol debugging and understanding. The verbose information is sent to stderr, or the stream set with <i><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a>(3)</i>.</p>
<p>You hardly ever want this enabled in production use, you almost always want this used when you debug/report problems.</p>
<p>To also get all the protocol data sent and received, consider using the <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</p>
<p><b>WARNING:</b> this may show sensitive contents from headers and data.</p> <h2>DEFAULT</h2>
<p>0, meaning disabled.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    /* ask libcurl to show us the verbose output */
    curl_easy_setopt(curl, CURLOPT_VERBOSE, 1L);
    /* Perform the request */
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_errorbuffer/">CURLOPT_ERRORBUFFER</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3), <b>curl_global_trace</b>(3)</p>
