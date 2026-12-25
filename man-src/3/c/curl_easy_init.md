---

title: "curl_easy_init(3)"
name: "curl_easy_init"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_init/"
description: "curl_easy_init – create an easy handle"
---

<p>curl_easy_init – create an easy handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURL *curl_easy_init();</code></pre><h2>DESCRIPTION</h2>
<p>This function allocates and returns an easy handle. Such a handle is used as input to other functions in the easy interface. This call must have a corresponding call to <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i> when the operation is complete.</p>
<p>The easy handle is used to hold and control a single network transfer. It is encouraged to reuse easy handles for repeated transfers.</p>
<p>An alternative way to get a new easy handle is to duplicate an already existing one with <i><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a>(3)</i>, which has the upside that it gets all the options that were set in the source handle set in the new copy as well.</p>
<p>If you did not already call <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> before calling this function, <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i> does it automatically. This can be lethal in multi-threaded cases for platforms where <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> is not thread-safe, and it may then result in resource problems because there is no corresponding cleanup.</p>
<p>You are strongly advised to not allow this automatic behavior, by calling <i><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a>(3)</i> yourself properly. See the description in <i><a href="/docs/linux/man/3-libcurl/">libcurl</a>(3)</i> of global environment requirements for details of how to use this function.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.1</p> <h2>RETURN VALUE</h2>
<p>If this function returns NULL, something went wrong and you cannot use the other curl functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_reset/">curl_easy_reset</a></b>(3), <b><a href="/docs/linux/man/3-curl_global_init/">curl_global_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3)</p>
