---
title: "CURLOPT_HSTS_CTRL(3)"
name: "curlopt_hsts_ctrl"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_hsts_ctrl/"
description: "CURLOPT_HSTS_CTRL – control HSTS behavior"
---

<p>CURLOPT_HSTS_CTRL – control HSTS behavior</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
#define CURLHSTS_ENABLE       (1L &lt;&lt; 0)
#define CURLHSTS_READONLYFILE (1L &lt;&lt; 1)
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_HSTS_CTRL, long bitmask);</code></pre><h2>DESCRIPTION</h2>
<p>HSTS (HTTP Strict Transport Security) means that an HTTPS server can instruct the client to not contact it again over clear-text HTTP for a certain period into the future. libcurl then automatically redirects HTTP attempts to such hosts to instead use HTTPS. This is done by libcurl retaining this knowledge in an in-memory cache.</p>
<p>Populate the long <i>bitmask</i> with the correct set of features to instruct libcurl how to handle HSTS for the transfers using this handle.</p> <h2>BITS</h2>
<dl> 
<dt>CURLHSTS_ENABLE</dt> 
<dd>Enable the in-memory HSTS cache for this handle.</dd> 
<dt>CURLHSTS_READONLYFILE</dt> 
<dd>Make the HSTS file (if specified) read-only - makes libcurl not save the cache to the file when closing the handle.</dd>
</dl> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects http only</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* enable HSTS */
    curl_easy_setopt(curl, CURLOPT_HSTS_CTRL, CURLHSTS_ENABLE);
    /* specify where to store the HSTS cache */
    curl_easy_setopt(curl, CURLOPT_HSTS, &quot;/home/user/.hsts-cache&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.74.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_ALTSVC</b>(3), <b>CURLOPT_CONNECT_TO</b>(3), <b>CURLOPT_HSTS</b>(3), <b><a href="/docs/linux/man/3-curlopt_resolve/">CURLOPT_RESOLVE</a></b>(3)</p>
