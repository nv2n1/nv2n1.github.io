---
title: "CURLOPT_RESOLVER_START_FUNCTION(3)"
name: "curlopt_resolver_start_function"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_resolver_start_function/"
description: "CURLOPT_RESOLVER_START_FUNCTION – callback called before a new name resolve is started"
---

<p>CURLOPT_RESOLVER_START_FUNCTION – callback called before a new name resolve is started</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int resolver_start_cb(void *resolver_state, void *reserved, void *userdata);
CURLcode curl_easy_setopt(CURL *handle,
                          CURLOPT_RESOLVER_START_FUNCTION,
                          resolver_start_cb);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>This callback function gets called by libcurl every time before a new resolve request is started.</p>
<p><i>resolver_state</i> points to a backend-specific resolver state. Currently only the ares resolver backend has a resolver state. It can be used to set up any desired option on the ares channel before it is used, for example setting up socket callback options.</p>
<p><i>reserved</i> is reserved.</p>
<p><i>userdata</i> is the user pointer set with the <i>CURLOPT_RESOLVER_START_DATA(3)</i> option.</p>
<p>The callback must return 0 on success. Returning a non-zero value causes the resolve to fail.</p> <h2>DEFAULT</h2>
<p>NULL (No callback)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>static int start_cb(void *resolver_state, void *reserved,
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
    curl_easy_setopt(curl, CURLOPT_RESOLVER_START_FUNCTION, start_cb);
    curl_easy_setopt(curl, CURLOPT_RESOLVER_START_DATA, curl);
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com&quot;);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.59.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b>CURLOPT_PREREQFUNCTION</b>(3), <b>CURLOPT_RESOLVER_START_DATA</b>(3)</p>
