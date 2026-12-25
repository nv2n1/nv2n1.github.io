---
title: "curlmopt_socketfunction(3)"
name: "curlmopt_socketfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_socketfunction/"
description: "curlmopt_socketfunction – callback informed about what to wait for"
---

<p>CURLMOPT_SOCKETFUNCTION – callback informed about what to wait for</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int socket_callback(CURL *easy,      /* easy handle */
                    curl_socket_t s, /* socket */
                    int what,        /* describes the socket */
                    void *clientp,   /* private callback pointer */
                    void *socketp);  /* private socket pointer */
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_SOCKETFUNCTION, socket_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>When the <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> function is called, it uses this callback to inform the application about updates in the socket (file descriptor) status by doing none, one, or multiple calls to the <b>socket_callback</b>. The callback function gets status updates with changes since the previous time the callback was called. If the given callback pointer is set to NULL, no callback is called.</p>
<p>libcurl then expects the application to monitor the sockets for the specific activities and tell libcurl again when something happens on one of them. Tell libcurl by calling <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i>.</p>
<p>This callback may get invoked at any time when interacting with libcurl. This may even happen after all transfers are done and is <i>likely</i> to happen <i>during</i> a call to <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i> when cached connections are shut down.</p> <h2>CALLBACK ARGUMENTS</h2>
<p><i>easy</i> identifies the specific transfer for which this update is related. Since this callback manages a whole multi handle, an application should not make assumptions about which particular handle that is passed here. It might even be an internal easy handle that the application did not add itself.</p>
<p><i>s</i> is the specific socket this function invocation concerns. If the <b>what</b> argument is not CURL_POLL_REMOVE then it holds information about what activity on this socket the application is supposed to monitor. Subsequent calls to this callback might update the <b>what</b> bits for a socket that is already monitored.</p>
<p>The socket callback should return 0 on success, and -1 on error. If this callback returns error, <b>all</b> transfers currently in progress in this multi handle are aborted and made to fail.</p>
<p><b>clientp</b> is set with <i><a href="/docs/linux/man/3-curlmopt_socketdata/">CURLMOPT_SOCKETDATA</a>(3)</i>.</p>
<p><b>socketp</b> is set with <i><a href="/docs/linux/man/3-curl_multi_assign/">curl_multi_assign</a>(3)</i> or NULL.</p>
<p>The <b>what</b> parameter informs the callback on the status of the given socket. It can hold one of these values:</p>
<dl> 
<dt>CURL_POLL_IN</dt> 
<dd>Wait for incoming data. For the socket to become readable.</dd> 
<dt>CURL_POLL_OUT</dt> 
<dd>Wait for outgoing data. For the socket to become writable.</dd> 
<dt>CURL_POLL_INOUT</dt> 
<dd>Wait for incoming and outgoing data. For the socket to become readable or writable.</dd> 
<dt>CURL_POLL_REMOVE</dt> 
<dd>The specified socket/file descriptor is no longer used by libcurl for any active transfer. It might soon be added again.</dd>
</dl> <h2>DEFAULT</h2>
<p>NULL (no callback)</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *ours;
};
static int sock_cb(CURL *e, curl_socket_t s, int what, void *cbp, void *sockp)
{
  struct priv *p = cbp;
  printf(&quot;our ptr: %p\n&quot;, p-&gt;ours);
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
<p><b><a href="/docs/linux/man/3-curlmopt_socketdata/">CURLMOPT_SOCKETDATA</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a></b>(3)</p>
