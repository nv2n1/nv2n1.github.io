---

title: "curl_multi_fdset(3)"
name: "curl_multi_fdset"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_fdset/"
description: "curl_multi_fdset – extract file descriptor information from a multi handle"
---

<p>curl_multi_fdset – extract file descriptor information from a multi handle</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_fdset(CURLM *multi_handle,
                           fd_set *read_fd_set,
                           fd_set *write_fd_set,
                           fd_set *exc_fd_set,
                           int *max_fd);</code></pre><h2>DESCRIPTION</h2>
<p>This function extracts file descriptor information from a given multi_handle. libcurl returns its <i>fd_set</i> sets. The application can use these to select() on, but be sure to <i>FD_ZERO</i> them before calling this function as <i><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a>(3)</i> only adds its own descriptors, it does not zero or otherwise remove any others. The <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> function should be called as soon as one of them is ready to be read from or written to.</p>
<p>The <i>read_fd_set</i> argument should point to an object of type <b>fd_set</b> that on returns specifies the file descriptors to be checked for being ready to read.</p>
<p>The <i>write_fd_set</i> argument should point to an object of type <b>fd_set</b> that on return specifies the file descriptors to be checked for being ready to write.</p>
<p>The <i>exc_fd_set</i> argument should point to an object of type <b>fd_set</b> that on return specifies the file descriptors to be checked for error conditions.</p>
<p>If no file descriptors are set by libcurl, <i>max_fd</i> contain -1 when this function returns. Otherwise it contains the highest descriptor number libcurl set. When libcurl returns -1 in <i>max_fd</i>, it is because libcurl currently does something that is not possible for your application to monitor with a socket and unfortunately you can then not know exactly when the current action is completed using select(). You then need to wait a while before you proceed and call <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> anyway. How long to wait? Unless <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i> gives you a lower number, we suggest 100 milliseconds or so, but you may want to test it out in your own particular conditions to find a suitable value.</p>
<p>When doing select(), you should use <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i> to figure out how long to wait for action. Call <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> even if no activity has been seen on the <b>fd_sets</b> after the timeout expires as otherwise internal retries and timeouts may not work as you would think and want.</p>
<p>If one of the sockets used by libcurl happens to be larger than what can be set in an <b>fd_set</b>, which on POSIX systems means that the file descriptor is larger than <b>FD_SETSIZE</b>, then libcurl tries to not set it. Setting a too large file descriptor in an <b>fd_set</b> implies an out of bounds write which can cause crashes, or worse. The effect of NOT storing it might possibly save you from the crash, but makes your program NOT wait for sockets it should wait for...</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  fd_set fdread;
  fd_set fdwrite;
  fd_set fdexcep;
  int maxfd;
  int rc;
  CURLMcode mresult;
  struct timeval timeout = { 1, 0 };
  CURLM *multi = curl_multi_init();
  do {
    /* call curl_multi_perform() */
    FD_ZERO(&amp;fdread);
    FD_ZERO(&amp;fdwrite);
    FD_ZERO(&amp;fdexcep);
    /* get file descriptors from the transfers */
    mresult = curl_multi_fdset(multi, &amp;fdread, &amp;fdwrite, &amp;fdexcep, &amp;maxfd);
    if(mresult != CURLM_OK) {
      fprintf(stderr, &quot;curl_multi_fdset() failed, code %d.\n&quot;, mresult);
      break;
    }
    /* wait for activity on one of the sockets */
    rc = select(maxfd + 1, &amp;fdread, &amp;fdwrite, &amp;fdexcep, &amp;timeout);
  } while(!mresult);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_wait/">curl_multi_wait</a></b>(3), <b>curl_multi_waitfds</b>(3), <b><a href="/docs/linux/man/2-select/">select</a></b>(2)</p>
