---

title: "curl_multi_add_handle(3)"
name: "curl_multi_add_handle"
section: "3"
letter: "c"
url: "/docs/linux/man/3-curl_multi_add_handle/"
description: "curl_multi_add_handle – add an easy handle to a multi session"
---

<p>curl_multi_add_handle – add an easy handle to a multi session</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;curl/curl.h&gt;
CURLMcode curl_multi_add_handle(CURLM *multi_handle, CURL *easy_handle);</code></pre><h2>DESCRIPTION</h2>
<p>Adds the <i>easy handle</i> to the <i>multi_handle</i>.</p>
<p>While an easy handle is added to a multi stack, you cannot and you must not use <i><a href="/docs/linux/man/3-curl_easy_perform/">curl_easy_perform</a>(3)</i> on that handle. After having removed the easy handle from the multi stack again, it is perfectly fine to use it with the easy interface again.</p>
<p>If the easy handle is not set to use a shared (<i><a href="/docs/linux/man/3-curlopt_share/">CURLOPT_SHARE</a>(3)</i>) cache, it is made to use a DNS cache that is shared between all easy handles within the multi handle when <i><a href="/docs/linux/man/3-curl_multi_add_handle/">curl_multi_add_handle</a>(3)</i> is called.</p>
<p>When an easy interface is added to a multi handle, it is set to use a shared connection cache owned by the multi handle. Removing and adding new easy handles does not affect the pool of connections or the ability to do connection reuse.</p>
<p>If you have <i><a href="/docs/linux/man/3-curlmopt_timerfunction/">CURLMOPT_TIMERFUNCTION</a>(3)</i> set in the multi handle (as you should if you are working event-based with <i><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a>(3)</i> and friends), that callback is called from within this function to ask for an updated timer so that your main event loop gets the activity on this handle to get started.</p>
<p>The easy handle remains added to the multi handle until you remove it again with <i><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a>(3)</i> - even when a transfer with that specific easy handle is completed.</p>
<p>You should remove the easy handle from the multi stack before you terminate first the easy handle and then the multi handle:</p>
<p>1 - <i><a href="/docs/linux/man/3-curl_multi_remove_handle/">curl_multi_remove_handle</a>(3)</i></p>
<p>2 - <i><a href="/docs/linux/man/3-curl_easy_cleanup/">curl_easy_cleanup</a>(3)</i></p>
<p>3 - <i><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a>(3)</i></p> <h2>PROTOCOLS</h2>
<p>This functionality affects all supported protocols</p> <h2>EXAMPLE</h2>
<pre>int main(void)
{
  /* init a multi stack */
  CURLM *multi = curl_multi_init();
  /* create two easy handles */
  CURL *http_handle = curl_easy_init();
  CURL *http_handle2 = curl_easy_init();
  /* add individual transfers */
  curl_multi_add_handle(multi, http_handle);
  curl_multi_add_handle(multi, http_handle2);
}</pre> <h2>AVAILABILITY</h2>
<p>Added in curl 7.9.6</p> <h2>RETURN VALUE</h2>
<p>This function returns a CURLMcode indicating success or error.</p>
<p>CURLM_OK (0) means everything was OK, non-zero means an error occurred, see <i><a href="/docs/linux/man/3-libcurl-errors/">libcurl-errors</a>(3)</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-curl_multi_cleanup/">curl_multi_cleanup</a></b>(3), <b>curl_multi_get_handles</b>(3), <b><a href="/docs/linux/man/3-curl_multi_init/">curl_multi_init</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_setopt/">curl_multi_setopt</a></b>(3), <b><a href="/docs/linux/man/3-curl_multi_socket_action/">curl_multi_socket_action</a></b>(3)</p>
