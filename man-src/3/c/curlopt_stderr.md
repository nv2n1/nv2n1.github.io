---
title: "curlopt_stderr(3)"
name: "curlopt_stderr"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_stderr/"
description: "curlopt_stderr – redirect stderr to another stream"
---

<p>CURLOPT_STDERR – redirect stderr to another stream</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_STDERR, FILE *stream);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a FILE * as parameter. Tell libcurl to use this <i>stream</i> instead of stderr when showing the progress meter and displaying <i><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a>(3)</i> data.</p>
<p>If you are using libcurl as a Windows DLL, this option causes an exception and a crash in the library since it cannot access a FILE * passed on from the application. A work-around is to instead use <i><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>stderr</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl;
  FILE *filep = fopen(&quot;dump&quot;, &quot;wb&quot;);
  if(!filep)
    return 1;
  curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    curl_easy_setopt(curl, CURLOPT_STDERR, filep);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
  fclose(filep);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_noprogress/">CURLOPT_NOPROGRESS</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_verbose/">CURLOPT_VERBOSE</a></b>(3)</p>
