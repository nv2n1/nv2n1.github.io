---
title: "curlmopt_socketdata(3)"
name: "curlmopt_socketdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_socketdata/"
description: "curlmopt_socketdata – custom pointer passed to the socket callback"
---

<p>CURLMOPT_SOCKETDATA – custom pointer passed to the socket callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_SOCKETDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>A data <i>pointer</i> to pass to the socket callback set with the <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i> option.</p>
<p>This pointer is not touched by libcurl but is only passed in as the socket callback's <b>clientp</b> argument.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *ours;
};
static int sock_cb(CURL *e, curl_socket_t s, int what, void *cbp, void *sockp)
{
  struct priv *p = sockp;
  printf(&quot;my ptr: %p\n&quot;, p-&gt;ours);
  if(what == CURL_POLL_REMOVE) {
    /* remove the socket from our collection */
  }
  if(what &amp; CURL_POLL_IN) {
    /* wait for read on this socket */
  }
  if(what &amp; CURL_POLL_OUT) {
    /* wait for write on this socket */
  }
  return 0;
}
int main(void)
{
  struct priv setup;
  CURLM *multi = curl_multi_init();
  /* ... use socket callback and custom pointer */
  curl_multi_setopt(multi, CURLMOPT_SOCKETFUNCTION, sock_cb);
  curl_multi_setopt(multi, CURLMOPT_SOCKETDATA, &amp;setup);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>Returns CURLM_OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a></b>(3)</p>
