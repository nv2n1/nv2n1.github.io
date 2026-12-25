---
title: "curlopt_address_scope(3)"
name: "curlopt_address_scope"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_address_scope/"
description: "curlopt_address_scope – scope id for IPv6 addresses"
---

<p>CURLOPT_ADDRESS_SCOPE – scope id for IPv6 addresses</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_ADDRESS_SCOPE, long scope);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a long specifying the scope id value to use when connecting to IPv6 addresses.</p> <h2>DEFAULT</h2>
<p>0</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>#include &lt;net/if.h&gt; /* for if_nametoindex() */
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    long my_scope_id;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    my_scope_id = if_nametoindex(&quot;eth0&quot;);
    curl_easy_setopt(curl, CURLOPT_ADDRESS_SCOPE, my_scope_id);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.19.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>. Returns CURLE_BAD_FUNCTION_ARGUMENT if set to a negative value.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_debugfunction/">CURLOPT_DEBUGFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_stderr/">CURLOPT_STDERR</a></b>(3)</p>
