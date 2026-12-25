---
title: "curlmopt_timerfunction(3)"
name: "curlmopt_timerfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_timerfunction/"
description: "curlmopt_timerfunction – callback to receive timeout values"
---

<p>CURLMOPT_TIMERFUNCTION – callback to receive timeout values</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
int timer_callback(CURLM *multi,    /* multi handle */
                   long timeout_ms, /* timeout in number of ms */
                   void *clientp);  /* private callback pointer */
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_TIMERFUNCTION, timer_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>Certain features, such as timeouts and retries, require you to call libcurl even when there is no activity on the file descriptors.</p>
<p>Your callback function <b>timer_callback</b> should install a single non-repeating timer with an expire time of <b>timeout_ms</b> milliseconds. When that timer fires, call either <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> or <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>, depending on which interface you use.</p>
<p>If this callback is called when a timer is already running, this new expire time <i>replaces</i> the former timeout. The application should then effectively cancel the old timeout and set a new timeout using this new expire time.</p>
<p>A <b>timeout_ms</b> value of -1 passed to this callback means you should delete the timer. All other values are valid expire times in number of milliseconds - including zero milliseconds.</p>
<p>The <b>timer_callback</b> is called when the timeout expire time is changed.</p>
<p>The <b>clientp</b> pointer is set with <i><a href="/docs/linux/man/3-curlmopt_timerdata/">CURLMOPT_TIMERDATA</a>(3)</i>.</p>
<p>The timer callback should return 0 on success, and -1 on error. If this callback returns error, <b>all</b> transfers currently in progress in this multi handle are aborted and made to fail.</p>
<p>This callback can be used instead of, or in addition to, <i><a href="/docs/linux/man/3-curl_multi_timeout/">curl_multi_timeout</a>(3)</i>.</p>
<p><b>WARNING:</b> do not call libcurl directly from within the callback itself when the <b>timeout_ms</b> value is zero, since it risks triggering an unpleasant recursive behavior that immediately calls another call to the callback with a zero timeout...</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *custom;
};
static int timerfunc(CURLM *multi, long timeout_ms, void *clientp)
{
  struct priv *mydata = clientp;
  printf(&quot;our ptr: %p\n&quot;, mydata-&gt;custom);
  if(timeout_ms &gt;= 0) {
    /* this is the new single timeout to wait for, including zero */
  }
  else {
    /* delete the timeout, nothing to wait for now */
  }
  return 0;
}
int main(void)
{
  struct priv mydata;
  CURLM *multi = curl_multi_init();
  curl_multi_setopt(multi, CURLMOPT_TIMERFUNCTION, timerfunc);
  curl_multi_setopt(multi, CURLMOPT_TIMERDATA, &amp;mydata);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.16.0</p> <h2>RETURN VALUE</h2>
<p><i><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a>(3)</i> returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_timerdata/">CURLMOPT_TIMERDATA</a></b>(3)</p>
