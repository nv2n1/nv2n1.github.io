---

title: "curl_multi_socket(3)"
name: "curl_multi_socket"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_socket/"
description: "curl_multi_socket – read/write available data"
---

<p>curl_multi_socket – read/write available data</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_socket(CURLM *multi_handle, curl_socket_t sockfd,
                            int *running_handles);</code></pre><h2>DESCRIPTION</h2>
<p>This function is deprecated. Use <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> instead with <b>ev_bitmask</b> set to 0.</p>
<p>At return, the integer <b>running_handles</b> points to contains the number of still running easy handles within the multi handle. When this number reaches zero, all transfers are complete/done. Note that when you call <i><a href="/docs/linux/man/3-curl_multi_socket/">curl_multi_socket</a>(3)</i> on a specific socket and the counter decreases by one, it DOES NOT necessarily mean that this exact socket/transfer is the one that completed. Use <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i> to figure out which easy handle that completed.</p>
<p>The <i><a href="/docs/linux/man/3-curl_multi_socket/">curl_multi_socket</a>(3)</i> functions inform the application about updates in the socket (file descriptor) status by doing none, one, or multiple calls to the socket callback function set with the <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i> option to <i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i>. They update the status with changes since the previous time the callback was called.</p>
<p>Get the timeout time by setting the <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i> option with <i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i>. Your application then gets called with information on how long to wait for socket actions at most before doing the timeout action: call the <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> function with the <b>sockfd</b> argument set to CURL_SOCKET_TIMEOUT. You can also use the <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i> function to poll the value at any given time, but for an event-based system using the callback is far better than relying on polling the timeout value.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* the event-library gets told when there activity on the socket 'fd',
     which we translate to a call to curl_multi_socket_action() */
  int running;
  int rc;
  int fd = 2;
  CURLM *multi = curl_multi_init();
  rc = curl_multi_socket(multi, fd, &amp;running);
}</pre> <h2>DEPRECATED</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_socket/">curl_multi_socket</a>(3)</i> is deprecated, use <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> instead.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>The return code is for the whole multi stack. Problems still might have occurred on individual transfers even when one of these functions return OK.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b>the</b>hiperfifo.c<b>example</b></p>
