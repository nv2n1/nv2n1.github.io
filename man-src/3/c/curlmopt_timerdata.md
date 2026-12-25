---
title: "curlmopt_timerdata(3)"
name: "curlmopt_timerdata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_timerdata/"
description: "curlmopt_timerdata – custom pointer to pass to timer callback"
---

<p>CURLMOPT_TIMERDATA – custom pointer to pass to timer callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_TIMERDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>A data <b>pointer</b> to pass to the timer callback set with the <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i> option.</p>
<p>This pointer is not touched by libcurl but is only be passed in to the timer callback's <b>clientp</b> argument.</p> <h2>DEFAULT</h2>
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
    /* this is the new single timeout to wait for */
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
<p><b><a href="/docs/linux/man/3-curlmopt_socketfunction/">CURLMOPT_SOCKETFUNCTION</a></b>(3), <b><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a></b>(3)</p>
