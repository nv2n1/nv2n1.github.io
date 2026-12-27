---
title: "CURLOPT_RESOLVER_START_DATA(3)"
name: "curlopt_resolver_start_data"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_resolver_start_data/"
description: "CURLOPT_RESOLVER_START_DATA – pointer passed to the resolver start callback"
---

<p>CURLOPT_RESOLVER_START_DATA – pointer passed to the resolver start callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_RESOLVER_START_DATA,
                          void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>pointer</i> is be untouched by libcurl and passed as the third argument in the resolver start callback set with <i>CURLOPT_RESOLVER_START_FUNCTION(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>static int resolver_start_cb(void *resolver_state, void *reserved,
                             void *userdata)
{
  (void)reserved;
  printf(&quot;Received resolver_state=%p userdata=%p\n&quot;,
         resolver_state, userdata);
  return 0;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    curl_easy_setopt(curl, CURLOPT_RESOLVER_START_FUNCTION, resolver_start_cb);
    curl_easy_setopt(curl, CURLOPT_RESOLVER_START_DATA, curl);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.59.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PREREQFUNCTION</b>(3), <b>CURLOPT_RESOLVER_START_FUNCTION</b>(3)</p>
