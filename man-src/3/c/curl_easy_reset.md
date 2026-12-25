---

title: "curl_easy_reset(3)"
name: "curl_easy_reset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_easy_reset/"
description: "curl_easy_reset – reset all options of a libcurl session handle"
---

<p>curl_easy_reset – reset all options of a libcurl session handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void curl_easy_reset(CURL *handle);</code></pre><h2>DESCRIPTION</h2>
<p>Re-initializes all options previously set on a specified curl handle to the default values. This puts back the handle to the same state as it was in when it was created with <i><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a>(3)</i>.</p>
<p>It does not change the following information kept in the handle: live connections, the Session ID cache, the DNS cache, the cookies, the shares or the alt-svc cache.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    /* ... the handle is used and options are set ... */
    curl_easy_reset(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.12.1</p> <h2>RETURN VALUE</h2>
<p>Nothing</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_duphandle/">curl_easy_duphandle</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_init/">curl_easy_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a></b>(3)</p>
