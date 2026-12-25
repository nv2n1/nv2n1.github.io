---

title: "curl_multi_socket_action(3)"
name: "curl_multi_socket_action"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_socket_action/"
description: "curl_multi_socket_action – read/write available data given an action"
---

<p>curl_multi_socket_action – read/write available data given an action</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_socket_action(CURLM *multi_handle,
                                   curl_socket_t sockfd,
                                   int ev_bitmask,
                                   int *running_handles);</code></pre><h2>DESCRIPTION</h2>
<p>When the application has detected action on a socket handled by libcurl, it should call <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> with the <b>sockfd</b> argument set to the socket with the action. When the events on a socket are known, they can be passed as an events bitmask <b>ev_bitmask</b> by first setting <b>ev_bitmask</b> to 0, and then adding using bitwise OR (|) any combination of events to be chosen from CURL_CSELECT_IN, CURL_CSELECT_OUT or CURL_CSELECT_ERR. When the events on a socket are unknown, pass 0 instead, and libcurl tests the descriptor internally. It is also permissible to pass CURL_SOCKET_TIMEOUT to the <b>sockfd</b> parameter in order to initiate the whole process or when a timeout occurs.</p>
<p>At return, <b>running_handles</b> points to the number of running easy handles within the multi handle. When this number reaches zero, all transfers are complete/done. When you call <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> on a specific socket and the counter decreases by one, it DOES NOT necessarily mean that this exact socket/transfer is the one that completed. Use <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i> to figure out which easy handle that completed.</p>
<p>The <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> function informs the application about updates in the socket (file descriptor) status by doing none, one, or multiple calls to the socket callback function set with the <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i> option to <i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i>. They update the status with changes since the previous time the callback was called.</p>
<p>Get the timeout time by setting the <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i> option with <i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i>. Your application then gets called with information on how long to wait for socket actions at most before doing the timeout action: call the <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> function with the <b>sockfd</b> argument set to CURL_SOCKET_TIMEOUT. You can also use the <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i> function to poll the value at any given time, but for an event-based system using the callback is far better than relying on polling the timeout value.</p>
<p>When this function returns error, the state of all transfers are uncertain and they cannot be continued. <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> should not be called again on the same multi handle after an error has been returned, unless first removing all the handles and adding new ones.</p> <h2>TYPICAL USAGE</h2>
<p>1. Create a multi handle</p>
<p>2. Set the socket callback with <i><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a>(3)</i></p>
<p>3. Set the timeout callback with <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i>, to get to know what timeout value to use when waiting for socket activities.</p>
<p>4. Add easy handles with curl_multi_add_handle()</p>
<p>5. Provide some means to manage the sockets libcurl is using, so you can check them for activity. This can be done through your application code, or by way of an external library such as libevent or glib.</p>
<p>6. Call curl_multi_socket_action(..., CURL_SOCKET_TIMEOUT, 0, ...) to kickstart everything. To get one or more callbacks called.</p>
<p>7. Wait for activity on any of libcurl's sockets, use the timeout value your callback has been told.</p>
<p>8, When activity is detected, call curl_multi_socket_action() for the socket(s) that got action. If no activity is detected and the timeout expires, call <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> with <i>CURL_SOCKET_TIMEOUT</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* the event-library gets told when there activity on the socket 'fd',
     which we translate to a call to curl_multi_socket_action() */
  int running = 0;
  int fd = 3; /* the descriptor that had action */
  int bitmask = 2; /* what activity that happened */
  CURLM *multi = curl_multi_init();
  CURLMcode mresult = curl_multi_socket_action(multi, fd, bitmask, &amp;running);
  if(mresult)
    printf(&quot;error: %s\n&quot;, curl_multi_strerror(mresult));
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b>the</b>hiperfifo.c<b>example</b></p>
