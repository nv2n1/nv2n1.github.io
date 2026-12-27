---
title: "CURLMOPT_NOTIFYFUNCTION(3)"
name: "curlmopt_notifyfunction"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curlmopt_notifyfunction/"
description: "CURLMOPT_NOTIFYFUNCTION – callback receiving notifications"
---

<p>CURLMOPT_NOTIFYFUNCTION – callback receiving notifications</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
void notify_callback(CURLM *multi,     /* multi handle */
                     unsigned int notification, /* notification type */
                     CURL *easy,       /* easy handle */
                     void *notifyp);   /* private notify pointer */
CURLMcode curl_multi_setopt(CURLM *handle, CURLMOPT_NOTIFYFUNCTION, notify_callback);</code></pre><h2>DESCRIPTION</h2>
<p>Pass a pointer to your callback function, which should match the prototype shown above.</p>
<p>When the multi handle processes transfers, changes can be observed by receiving notifications about them. This can eliminate the need to constantly interrogate the multi handle to observe such changes to act on them.</p>
<p>Notifications are collected and dispatched to the application's callback function at an appropriate time.</p>
<p>The notify callback is different from other callbacks in that it can use more libcurl API functions. Apart from <i><a href="/docs/linux/man/3-curl_multi_perform/">curl_multi_perform</a>(3)</i>, <i><a href="/docs/linux/man/3-curl_multi_socket/">curl_multi_socket</a>(3)</i>, <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i>, <i>curl_multi_socket_all(3)</i> and <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i> it may call all other methods on the multi and easy handles. This includes adding and removing easy handles to/from the multi handle.</p>
<p>This callback may get invoked at any time when interacting with libcurl. This may even happen after all transfers are done and <i>may also</i> happen <i>during</i> a call to <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i> when cached connections are shut down.</p> <h2>CALLBACK ARGUMENTS</h2>
<p><i>multi</i> identifies the multi handle that triggered the notification.</p>
<p><b>notification</b> is the type of notification, e.g. what happened. The following types are available right now. In the future, new ones might be added.</p>
<dl> 
<dt>CURLMNOTIFY_INFO_READ</dt> 
<dd>When enabled via <i>curl_multi_notify_enable(3)</i>, this informs the application that there are new messages to be processed via <i><a href="/docs/linux/man/3-curl_multi_info_read/">curl_multi_info_read</a>(3)</i>. <p>This notification happens whenever a message is added to an empty message stack in the multi handle and not for subsequent additions. The notification callback is then expected to read all available message, emptying the stack, so a subsequent addition triggers the notification again.</p> <p>The <i>easy</i> handle passed is an internal handle.</p> </dd> 
<dt>CURLMNOTIFY_EASY_DONE</dt> 
<dd>When enabled via <i>curl_multi_notify_enable(3)</i>, this notification is triggered when an easy handle has finished. This happens both for successful and failed transfers. <p>The <i>easy</i> handle passed is the transfer that is done. This <i>may</i> be an internal handle when DoH or other features are used.</p> <p><i>easy</i> identifies the transfer involved. This may be one of the application's own easy handle or an internal handle.</p> <p><b>notifyp</b> is set with <i>CURLMOPT_NOTIFYDATA(3)</i>.</p> </dd>
</dl> <h2>DEFAULT</h2>
<p>NULL (no callback)</p> <h2>PROTOCOLS</h2>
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
<p><b>CURLMOPT_NOTIFYDATA</b>(3), <b>curl_multi_notify_disable</b>(3), <b>curl_multi_notify_enable</b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a></b>(3)</p>
