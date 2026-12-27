---
title: "curl_multi_notify_disable(3)"
name: "curl_multi_notify_disable"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_notify_disable/"
description: "curl_multi_notify_disable – disable a notification type"
---

<p>curl_multi_notify_disable – disable a notification type</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_notify_disable(CURLM *multi_handle,
                                    unsigned int notification);</code></pre><h2>DESCRIPTION</h2>
<p>Disables collecting the given notification type in the multi handle. A callback function installed via <i>CURLMOPT_NOTIFYFUNCTION(3)</i> is no longer called when this notification happens.</p>
<p>Only when a notification callback is installed <i>and</i> a notification is enabled are these collected and dispatched to the callback.</p>
<p>Several notification types can be enabled at the same time. Disabling an already disabled notification is not an error.</p>
<p>A notification can be enabled again via <i>curl_multi_notify_enable(3)</i>.</p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  int rc;
  CURLM *multi = curl_multi_init();
  rc = curl_multi_notify_disable(multi, CURLMNOTIFY_INFO_READ);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 8.17.0</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p>
<p>The return code is for the whole multi stack. Problems still might have occurred on individual transfers even when one of these functions return OK.</p> <h2>SEE ALSO</h2>
<p><b>CURLMOPT_NOTIFYDATA</b>(3), <b>CURLMOPT_NOTIFYFUNCTION</b>(3), <b>curl_multi_notify_enable</b>(3)</p>
