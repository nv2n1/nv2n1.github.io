---
title: "curlopt_closesocketdata(3)"
name: "curlopt_closesocketdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_closesocketdata/"
description: "curlopt_closesocketdata – pointer passed to the socket close callback"
---

<p>CURLOPT_CLOSESOCKETDATA – pointer passed to the socket close callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_CLOSESOCKETDATA,
                          void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>pointer</i> that remains untouched by libcurl and passed as the first argument in the closesocket callback set with <i><a href="/docs/linux/man/3-curlopt_closesocketfunction/">CURLOPT_CLOSESOCKETFUNCTION</a>(3)</i>.</p>
<p>Note that when using multi/share handles, your callback may get invoked even after the easy handle has been cleaned up. The callback and data is inherited by a new connection and that connection may live longer than the transfer itself in the multi/share handle's connection cache.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *custom;
};
static int closesocket(void *clientp, curl_socket_t item)
{
  struct priv *my = clientp;
  printf(&quot;our ptr: %p\n&quot;, my-&gt;custom);
  printf(&quot;libcurl wants to close %d now\n&quot;, (int)item);
  return 0;
}
int main(void)
{
  struct priv myown;
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    /* call this function to close sockets */
    curl_easy_setopt(curl, CURLOPT_CLOSESOCKETFUNCTION, closesocket);
    curl_easy_setopt(curl, CURLOPT_CLOSESOCKETDATA, &amp;myown);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.21.7</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_easy_setopt/">curl_easy_setopt</a>(3)</i> returns a CURLcode indicating success or error.</p>
<p>CURLE_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_closesocketfunction/">CURLOPT_CLOSESOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a></b>(3)</p>
