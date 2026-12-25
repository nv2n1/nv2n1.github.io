---

title: "curl_multi_timeout(3)"
name: "curl_multi_timeout"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_timeout/"
description: "curl_multi_timeout – how long to wait for action before proceeding"
---

<p>curl_multi_timeout – how long to wait for action before proceeding</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_timeout(CURLM *multi_handle, long *timeout);</code></pre><h2>DESCRIPTION</h2>
<p>An application using the libcurl multi interface should call <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i> to figure out how long it should wait for socket actions - at most - before proceeding.</p>
<p>Proceeding means either doing the socket-style timeout action: call the <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> function with the <b>sockfd</b> argument set to CURL_SOCKET_TIMEOUT, or call <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> if you are using the simpler and older multi interface approach.</p>
<p>The timeout value returned in the long <b>timeout_ms</b> points to, is in number of milliseconds at this moment. If 0, it means you should proceed immediately without waiting for anything. If it returns -1, there is no timeout at all set.</p>
<p>An application that uses the <i>multi_socket</i> API should not use this function. It should instead use the <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i> option for proper and desired behavior.</p>
<p>Note: if libcurl returns a -1 timeout here, it means that libcurl currently has no stored timeout value. You must not wait too long (more than a few seconds perhaps) before you call <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> again.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  struct timeval timeout;
  long timeo;
  fd_set fdread;
  fd_set fdwrite;
  fd_set fdexcep;
  int maxfd = 2;
  CURLM *multi = curl_multi_init();
  curl_multi_timeout(multi, &amp;timeo);
  if(timeo &lt; 0)
    /* no set timeout, use a default */
    timeo = 980;
  timeout.tv_sec = timeo / 1000;
  timeout.tv_usec = (timeo % 1000) * 1000;
  /* wait for activities no longer than the set timeout */
  select(maxfd + 1, &amp;fdread, &amp;fdwrite, &amp;fdexcep, &amp;timeout);
}</pre> <h2>TYPICAL USAGE</h2>
<p>Call <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i>, then wait for action on the sockets. Figure out which sockets to wait for by calling <i><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a>(3)</i>.</p>
<p>When there is activity or timeout, call <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i> and then loop - until all transfers are complete.</p> <h2>AVAILABILITY</h2>
<p>Added in curl 7.15.4</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_fdset/">curl_multi_fdset</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket/">curl_multi_socket</a></b>(3)</p>
