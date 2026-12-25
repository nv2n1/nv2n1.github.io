---
title: "curlopt_sockoptdata(3)"
name: "curlopt_sockoptdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlopt_sockoptdata/"
description: "curlopt_sockoptdata – pointer to pass to sockopt callback"
---

<p>CURLOPT_SOCKOPTDATA – pointer to pass to sockopt callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLcode curl_easy_setopt(CURL *handle, CURLOPT_SOCKOPTDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a <i>pointer</i> that is untouched by libcurl and passed as the first argument in the sockopt callback set with <i><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a>(3)</i>.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>static int sockopt_callback(void *clientp, curl_socket_t curlfd,
                            curlsocktype purpose)
{
  int val = *(int *)clientp;
  setsockopt((int)curlfd, SOL_SOCKET, SO_RCVBUF,
             (const char *)&amp;val, sizeof(val));
  return CURL_SOCKOPT_OK;
}
int main(void)
{
  CURL *curl = curl_easy_init();
  if(curl) {
    CURLcode result;
    int recvbuffersize = 256 * 1024;
    curl_easy_setopt(curl, CURLOPT_URL, &quot;https://example.com/&quot;);
    /* call this function to set options for the socket */
    curl_easy_setopt(curl, CURLOPT_SOCKOPTFUNCTION, sockopt_callback);
    curl_easy_setopt(curl, CURLOPT_SOCKOPTDATA, &amp;recvbuffersize);
    result = curl_easy_perform(curl);
    curl_easy_cleanup(curl);
  }
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.0</p> <h2>RETURN VALUE</h2>
<p>Returns <i>CURLE_OK</i> if the option is supported, and <i>CURLE_UNKNOWN_OPTION</i> if not.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlopt_opensocketfunction/">CURLOPT_OPENSOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlopt_sockoptfunction/">CURLOPT_SOCKOPTFUNCTION</a></b>(3)</p>
