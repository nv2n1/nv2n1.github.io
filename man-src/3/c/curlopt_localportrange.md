---
title: "curlopt_localportrange(3)"
name: "curlopt_localportrange"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_localportrange/"
description: "curlopt_localportrange – number of additional local ports to try"
---

<p>CURLOPT_LOCALPORTRANGE – number of additional local ports to try</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_LOCALPORTRANGE,
                          long range);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long. The <i>range</i> argument is the number of attempts libcurl makes to find a working local port number. It starts with the given <i><a href="/docs/linux/man/3-curlopt_localport/">CURLOPT_LOCALPORT</a>(3)</i> and adds one to the number for each retry. Setting this option to 1 or below makes libcurl only do one try for the exact port number. Port numbers by nature are scarce resources that are busy at times so setting this value to something too low might cause unnecessary connection setup failures.</p> <h2>DEFAULT</h2>
<p>1</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/foo.bin&quot;);
    curl_easy_setopt(curl, CURLOPT_LOCALPORT, 49152L);
    /* and try 20 more ports following that */
    curl_easy_setopt(curl, CURLOPT_LOCALPORTRANGE, 20L);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.2</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_interface/">CURLOPT_INTERFACE</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_localport/">CURLOPT_LOCALPORT</a></b>(3)</p>
