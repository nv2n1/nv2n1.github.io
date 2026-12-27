---
title: "CURLMOPT_NOTIFYDATA(3)"
name: "curlmopt_notifydata"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_notifydata/"
description: "CURLMOPT_NOTIFYDATA – custom pointer passed to the notification callback"
---

<p>CURLMOPT_NOTIFYDATA – custom pointer passed to the notification callback</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_NOTIFYDATA, void *pointer);</code></pre><h2>DESCRIPTION</h2>
<p>A data <i>pointer</i> to pass to the notification callback set with the <i>CURLMOPT_NOTIFYFUNCTION(3)</i> option.</p>
<p>This pointer is not touched by libcurl but is only passed in as the notification callback's <b>clientp</b> argument.</p> <h2>DEFAULT</h2>
<p>NULL</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>struct priv {
  void *ours;
};
static void notify_cb(CURLM *multi, unsigned int notification,
                      CURL *easy, void *notifyp)
{
  struct priv *p = notifyp;
  printf(&quot;my ptr: %p\n&quot;, p-&gt;ours);
  /* ... */
}
int main(void)
{
  struct priv setup;
  CURLM *multi = curl_multi_init();
  /* ... use socket callback and custom pointer */
  curl_multi_setopt(multi, CURLMOPT_NOTIFYFUNCTION, notify_cb);
  curl_multi_setopt(multi, CURLMOPT_NOTIFYDATA, &amp;setup);
  curl_multi_notify_enable(multi, CURLMNOTIFY_INFO_READ);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.17.0</p> <h2>RETURN VALUE</h2>
<p>Returns CURLM_OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_NOTIFYFUNCTION</b>(3), <b>curl_multi_notify_disable</b>(3), <b>curl_multi_notify_enable</b>(3)</p>
