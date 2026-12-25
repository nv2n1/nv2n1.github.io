---

title: "curl_easy_duphandle(3)"
name: "curl_easy_duphandle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_duphandle/"
description: "curl_easy_duphandle – clone an easy handle"
---

<p>curl_easy_duphandle – clone an easy handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURL *curl_easy_duphandle(CURL *handle);</code></pre><h2>DESCRIPTION</h2>
<p>This function returns a new curl handle, a duplicate, using all the options previously set in the input curl <i>handle</i>. Both handles can subsequently be used independently and they must both be freed with <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i>.</p>
<p>Any options that the input handle has been told to point to (as opposed to copy) with previous calls to <i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i>, are pointed to by the new handle as well. You must therefore make sure to keep the data around until both handles have been cleaned up.</p>
<p>The new handle does <b>not</b> inherit any state information, no connections, no SSL sessions and no cookies. It also does not inherit any share object states or options (created as if <i><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a>(3)</i> was set to NULL).</p>
<p>If the source handle has HSTS or alt-svc enabled, the duplicate gets data read data from the main filename to populate the cache.</p>
<p>In multi-threaded programs, this function must be called in a synchronous way, the input handle may not be in use when cloned.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    CURL *nother;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    nother = curl_easy_duphandle(curl);
    result = curl_easy_perform(nother);
    curl_easy_cleanup(nother);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9</p> <h2>RETURN VALUE</h2>
<p>If this function returns NULL, something went wrong and no valid handle was returned.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a></b>(3), <b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3)</p>
